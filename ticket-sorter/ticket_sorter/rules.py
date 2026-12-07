# Topic rules: which words point to which topic.
keywords = {
    "log in": "account",
    "open": "opening hours",
    "close": "opening hours",
    "deliver": "delivery",
    "ship": "delivery",
    "return": "returns",
    "refund": "returns",
    "pay": "payment",
    "card": "payment",
}


def find_topic(text):
    text = text.lower()
    for word, topic in keywords.items():
        if word in text:
            return topic
    return "other"
