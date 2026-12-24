# The shape of a triage answer: Pydantic checks every answer the AI sends back.
from typing import Literal

from pydantic import BaseModel


class Triage(BaseModel):
    topic: Literal["delivery", "returns", "payment", "opening hours", "account", "other"]
    urgency: Literal["low", "medium", "high"]
    reply: str
