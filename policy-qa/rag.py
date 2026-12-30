# RAG: answer from Larkvale's policies, and say which section was used.
import boto3

import settings
from chroma_search import search

# Example prices for Amazon Nova Micro in us-east-1, in US dollars per 1 million tokens.
# From the Amazon Bedrock pricing page, December 2026. Check today's prices there.
PRICE_IN = 0.035
PRICE_OUT = 0.14

client = boto3.client("bedrock-runtime", region_name=settings.AWS_REGION)

SYSTEM_PROMPT = """You answer questions from customers of Larkvale, an online shop.
Answer only from the numbered policy sections you are given.
After each fact, write the number of its section in square brackets, like [1].
If the sections don't answer the question, say only: I don't know."""


def cost_of(usage):
    cost_in = usage["inputTokens"] * PRICE_IN / 1_000_000
    cost_out = usage["outputTokens"] * PRICE_OUT / 1_000_000
    return cost_in + cost_out


def ask_model(system, text):
    response = client.converse(
        modelId=settings.MODEL_ID,
        system=[{"text": system}],
        messages=[{"role": "user", "content": [{"text": text}]}],
        inferenceConfig={"maxTokens": 300, "temperature": 0},
    )
    usage = response["usage"]
    cost = cost_of(usage)
    print(f"[{usage['inputTokens']} in, {usage['outputTokens']} out, ${cost:.6f}]")
    return response["output"]["message"]["content"][0]["text"]


def ask(question):
    context = ""
    sources = []
    for number, (score, chunk) in enumerate(search(question), start=1):
        source = f"{chunk['source']} > {chunk['section']}"
        context += f"[{number}] {source}\n{chunk['text']}\n\n"
        sources.append(f"[{number}] {source}")
    text = f"Policy sections:\n\n{context}Question: {question}"
    return ask_model(SYSTEM_PROMPT, text), sources


if __name__ == "__main__":
    while True:
        question = input("Question: ")
        if question == "quit":
            break
        answer, sources = ask(question)
        print(answer)
        print("Sources:")
        for source in sources:
            print("  " + source)
