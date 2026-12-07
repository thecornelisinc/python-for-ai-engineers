import pytest
from pydantic import ValidationError

from ticket_sorter.models import Ticket


def test_id_must_be_a_number():
    with pytest.raises(ValidationError):
        Ticket(id="fifty", customer="Ada", subject="Hours", message="Open on Sunday?")
