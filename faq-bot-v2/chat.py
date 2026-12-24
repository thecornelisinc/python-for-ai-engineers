# FAQ Bot v2 chat: talk to Lark until you type quit.
import settings
from bot import client, cost_of, facts

instructions = "You are Lark, Larkvale's help desk bot. Answer in one or two sentences."
MAX_INPUT_TOKENS = 150   # small on purpose, so we see it happen


def stream_reply(messages, summary, usage):
    response = client.converse_stream(
        modelId=settings.MODEL_ID,
        messages=messages,
        system=[{"text": f"{instructions}\nFacts:\n{facts}\nEarlier: {summary}"}],
    )
    for event in response["stream"]:
        if "contentBlockDelta" in event:
            yield event["contentBlockDelta"]["delta"]["text"]
        if "metadata" in event:
            usage.update(event["metadata"]["usage"])


def summarise(old_messages, summary):
    text = f"Summary so far: {summary}\n"
    for message in old_messages:
        text += f"{message['role']}: {message['content'][0]['text']}\n"
    request = "Sum up this chat in two sentences. Keep the customer's name.\n" + text
    response = client.converse(
        modelId=settings.MODEL_ID,
        messages=[{"role": "user", "content": [{"text": request}]}],
    )
    return response["output"]["message"]["content"][0]["text"]


messages = []
summary = "nothing yet"
while True:
    question = input("You: ").strip()
    if question == "quit":
        break
    messages.append({"role": "user", "content": [{"text": question}]})
    usage = {}
    print("Lark: ", end="")
    reply = ""
    for piece in stream_reply(messages, summary, usage):
        print(piece, end="", flush=True)
        reply += piece
    print()
    messages.append({"role": "assistant", "content": [{"text": reply}]})
    print(f"  [{usage['inputTokens']} tokens in, ${cost_of(usage):.6f}]")
    if usage["inputTokens"] > MAX_INPUT_TOKENS:
        summary = summarise(messages[:-2], summary)
        messages = messages[-2:]
        print(f"  [older messages summed up, {len(messages)} kept]")
