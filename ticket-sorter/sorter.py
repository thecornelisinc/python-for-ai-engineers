# Ticket Sorter: sorts Larkvale's support tickets by topic.
import json
from pathlib import Path

from pydantic import ValidationError

from models import Ticket
from report import save_report

folder = Path("tickets")
counts = {}
rows = []
skipped = []
for path in sorted(folder.glob("*.json")):
    data = json.loads(path.read_text(encoding="utf-8"))
    try:
        ticket = Ticket.model_validate(data)
        topic = ticket.topic()
        rows.append([ticket.id, ticket.customer, topic])
        counts[topic] = counts.get(topic, 0) + 1
    except ValidationError as error:
        print(f"Skipped {path.name}: {error}")
        skipped.append(path.name)

for topic, count in counts.items():
    print(f"{topic}: {count}")

report = save_report(rows)
print(f"Saved {report} with {len(rows)} tickets, skipped {len(skipped)}")
