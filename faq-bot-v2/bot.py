# FAQ Bot v2: Larkvale's help desk bot, now with AI on Amazon Bedrock.
import boto3

import settings

# Example prices for Amazon Nova Micro in us-east-1, in US dollars per 1 million tokens.
# From the Amazon Bedrock pricing page, December 2026. Check today's prices there.
PRICE_IN = 0.035
PRICE_OUT = 0.14

client = boto3.client("bedrock-runtime", region_name=settings.AWS_REGION)

facts = """Larkvale is an online shop.
We're open 9:00 to 17:00, Monday to Saturday.
Delivery costs $4.99, or free from $50.
You can return any item within 30 days for a full refund.
We take all major cards."""


def cost_of(usage):
    cost_in = usage["inputTokens"] * PRICE_IN / 1_000_000
    cost_out = usage["outputTokens"] * PRICE_OUT / 1_000_000
    return cost_in + cost_out


def ask(question, temperature=0.2):
    prompt = (
        "You are Lark, Larkvale's help desk bot. Answer in one or two short sentences, "
        f"using only these facts:\n{facts}\n\nQuestion: {question}"
    )
    response = client.converse(
        modelId=settings.MODEL_ID,
        messages=[{"role": "user", "content": [{"text": prompt}]}],
        inferenceConfig={"maxTokens": 300, "temperature": temperature},
    )
    usage = response["usage"]
    cost = cost_of(usage)
    print(f"[{usage['inputTokens']} in, {usage['outputTokens']} out, ${cost:.6f}]")
    print("Stop reason:", response["stopReason"])
    return response["output"]["message"]["content"][0]["text"]


if __name__ == "__main__":
    print(ask("Are you around on Saturday afternoon?"))
