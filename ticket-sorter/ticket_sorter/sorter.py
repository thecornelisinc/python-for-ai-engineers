# Ticket Sorter: sorts Larkvale's support tickets by topic.
import json
import logging
from pathlib import Path

import httpx
from pydantic import ValidationError

from ticket_sorter import settings
from ticket_sorter.api import download_new_tickets
from ticket_sorter.models import Ticket
from ticket_sorter.report import save_report

logging.basicConfig(
    filename="sorter.log",
    level=settings.LOG_LEVEL,
    format="%(asctime)s %(levelname)s %(message)s",
)
logger = logging.getLogger(__name__)

folder = Path("tickets")
try:
    downloaded = download_new_tickets(folder)
    print(f"Downloaded {downloaded} new tickets")
except httpx.HTTPError as error:
    logger.error(f"Could not download new tickets: {error}")
    print("Could not download new tickets, sorting the ones we have")
counts = {}
rows = []
skipped = []
logger.info(f"Sorting tickets from the {folder} folder")
for path in sorted(folder.glob("*.json")):
    data = json.loads(path.read_text(encoding="utf-8"))
    try:
        ticket = Ticket.model_validate(data)
        topic = ticket.topic()
        rows.append([ticket.id, ticket.customer, topic])
        counts[topic] = counts.get(topic, 0) + 1
        logger.debug(f"Ticket {ticket.id}: {topic}")
    except ValidationError as error:
        logger.warning(f"Skipped {path.name}: {error}")
        skipped.append(path.name)

for topic, count in counts.items():
    print(f"{topic}: {count}")

report = save_report(rows)
logger.info(f"Saved {report} with {len(rows)} tickets")
print(f"Saved {report} with {len(rows)} tickets, skipped {len(skipped)}")
