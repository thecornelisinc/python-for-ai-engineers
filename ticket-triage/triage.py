# Ticket Triage AI: the AI reads each support ticket and sorts it.
import json
import time
from pathlib import Path

import boto3
from botocore.config import Config
from pydantic import ValidationError

import settings
from models import Triage

config = Config(
    connect_timeout=5,
    read_timeout=60,
    retries={"max_attempts": 3, "mode": "standard"},
)
client = boto3.client("bedrock-runtime", region_name=settings.AWS_REGION, config=config)
TICKETS = Path("../ticket-sorter/tickets")
MAX_ATTEMPTS = 3
MAX_TICKETS = 20

SYSTEM_PROMPT = """You are the triage assistant for Larkvale's support team.
Larkvale is an online shop. You read one customer ticket at a time.
Answer with one JSON object and nothing else, with these keys:
"topic": delivery, returns, payment, opening hours, account or other
"urgency": low, medium or high
"reply": a friendly draft reply to the customer, two sentences at most
Never promise refunds, dates or prices.
A person checks every reply before it is sent."""

TICKET_TEMPLATE = """Ticket from {customer}
Subject: {subject}
Message: {message}"""

EXAMPLES = [
    {
        "customer": "Nina Park",
        "subject": "Dented box",
        "message": "The box arrived dented, but the lamp inside works fine.",
        "answer": {
            "topic": "delivery",
            "urgency": "low",
            "reply": "Hi Nina, sorry about the box. Glad the lamp works! - Larkvale Support",
        },
    },
    {
        "customer": "Tom Reed",
        "subject": "Wrong address",
        "message": "I typed the wrong street, and my order ships today!",
        "answer": {
            "topic": "delivery",
            "urgency": "high",
            "reply": "Hi Tom, we're on it. A colleague is checking now. - Larkvale Support",
        },
    },
]


def message(role, text):
    return {"role": role, "content": [{"text": text}]}


def build_messages(ticket):
    messages = []
    for example in EXAMPLES:
        messages.append(message("user", TICKET_TEMPLATE.format(**example)))
        messages.append(message("assistant", json.dumps(example["answer"])))
    messages.append(message("user", TICKET_TEMPLATE.format(**ticket)))
    return messages


class TriageError(Exception):
    """The AI gave no valid answer, even after every retry."""


def ask_model(ticket):
    response = client.converse(
        modelId=settings.MODEL_ID,
        system=[{"text": SYSTEM_PROMPT}],
        messages=build_messages(ticket),
        inferenceConfig={"maxTokens": 300, "temperature": 0},
    )
    usage = response["usage"]
    print(f"[{usage['inputTokens']} in, {usage['outputTokens']} out]")
    return response["output"]["message"]["content"][0]["text"]


def triage(ticket):
    for attempt in range(1, MAX_ATTEMPTS + 1):
        text = ask_model(ticket)
        try:
            return Triage.model_validate_json(text)
        except ValidationError:
            print(f"  attempt {attempt} failed the check")
            if attempt < MAX_ATTEMPTS:
                time.sleep(2 ** (attempt - 1))
    raise TriageError(f"no valid answer after {MAX_ATTEMPTS} attempts")


if __name__ == "__main__":
    results = []
    to_a_person = []
    for path in sorted(TICKETS.glob("*.json"))[:MAX_TICKETS]:
        ticket = json.loads(path.read_text(encoding="utf-8"))
        try:
            result = triage(ticket)
        except TriageError as error:
            print(f"Ticket {ticket['id']}: {error}, sent to a person")
            to_a_person.append(ticket["id"])
            continue
        results.append({"id": ticket["id"], **result.model_dump()})
        print(f"Ticket {ticket['id']}: {result.topic}, {result.urgency}")
    Path("triage.json").write_text(json.dumps(results, indent=2), encoding="utf-8")
    print(f"Triaged {len(results)} tickets, {len(to_a_person)} sent to a person")
