from ticket_sorter.rules import find_topic


def test_opening_hours():
    assert find_topic("Are you open on Sunday?") == "opening hours"


def test_refund_goes_to_returns():
    assert find_topic("I want a refund for my order") == "returns"


def test_no_keyword_is_other():
    assert find_topic("Do you offer gift wrapping?") == "other"


def test_login_problem():
    assert find_topic("I can't log in, the page won't open") == "account"


def test_shipped_parcel_is_delivery():
    assert find_topic("My card was charged but the parcel never shipped") == "delivery"
