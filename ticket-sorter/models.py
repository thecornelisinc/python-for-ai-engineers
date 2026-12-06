# The Ticket model: what one support ticket holds.
from pydantic import BaseModel

from rules import find_topic


class Ticket(BaseModel):
    id: int
    customer: str
    subject: str
    message: str

    def topic(self):
        return find_topic(self.subject + " " + self.message)
