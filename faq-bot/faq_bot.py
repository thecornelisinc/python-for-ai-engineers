# FAQ Bot v1: Larkvale's help desk bot (no AI yet).
bot_name = "Lark"
shop = "Larkvale"
opens = 9
closes = 17
delivery_price = 4.99
free_delivery_from = 50
answers = {
    "opening hours": f"We're open {opens}:00 to {closes}:00, Monday to Saturday.",
    "delivery": f"Delivery costs ${delivery_price}, or free from ${free_delivery_from}.",
    "returns": "You can return any item within 30 days for a full refund.",
}
answers["payment"] = "We take all major cards."
keywords = {
    "open": "opening hours",
    "close": "opening hours",
    "deliver": "delivery",
    "shipping": "delivery",
    "return": "returns",
    "refund": "returns",
    "pay": "payment",
    "card": "payment",
}


def greet():
    print(f"Hi! I'm {bot_name}, the {shop} help desk bot.")
    name = input("What's your name? ")
    return name.strip().title()


def show_topics():
    print("I can help with:")
    for topic in answers:
        print(f"- {topic}")


def find_answer(question):
    if question in answers:
        return answers[question]
    for word, topic in keywords.items():
        if word in question:
            return answers[topic]
    return "Sorry, I don't know that one yet. Try: " + ", ".join(answers)


def chat(name):
    question = ""
    while question != "quit":
        question = input("You: ").strip().lower()
        if question == "quit":
            print(f"{bot_name}: Bye, {name}! Thanks for visiting {shop}.")
        else:
            print(f"{bot_name}: {find_answer(question)}")


def test_bot():
    questions = [
        "When do you open?",
        "How much is shipping?",
        "Do you take cards?",
        "Can I send my shoes back?",
        "I want to open a business account",
        "My parcel never arrived",
    ]
    for question in questions:
        print(f"Q: {question}")
        print(f"A: {find_answer(question.lower())}")


name = greet()
print(f"Nice to meet you, {name}!")
show_topics()
chat(name)
