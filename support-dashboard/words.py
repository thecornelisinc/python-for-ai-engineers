# Text to numbers: count our keywords in each message.
import numpy as np

words = ["open", "late", "refund", "card"]


def to_numbers(message):
    counts = []
    for word in words:
        counts.append(message.lower().count(word))
    return np.array(counts)


new = to_numbers("My parcel is late. Very late!")
a = to_numbers("Are you open on Sunday?")
b = to_numbers("Why is my delivery so late?")
print("new:", new)
print("a:  ", a)
print("b:  ", b)
print("Difference from a:", abs(new - a).sum())
print("Difference from b:", abs(new - b).sum())
