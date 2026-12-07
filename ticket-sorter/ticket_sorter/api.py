# Downloads new tickets from Larkvale's tickets API into the tickets folder.
import json

import httpx

from ticket_sorter import settings


def download_new_tickets(folder):
    response = httpx.get(
        f"{settings.TICKETS_API_URL}/tickets/new",
        headers={"X-API-Key": settings.TICKETS_API_KEY},
        timeout=10,
    )
    response.raise_for_status()
    tickets = response.json()
    for ticket in tickets:
        path = folder / f"ticket-{ticket['id']:03d}.json"
        path.write_text(json.dumps(ticket, indent=2), encoding="utf-8")
    return len(tickets)
