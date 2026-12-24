# A toy language model: it learns which word comes next, then writes on its own.
import random

text = (
    "delivery is free from 50 dollars . "
    "delivery takes three days . "
    "returns are free for 30 days . "
    "we are open from 9 to 5 ."
)
words = text.split()

follows = {}
for i in range(len(words) - 1):
    word = words[i]
    if word not in follows:
        follows[word] = []
    follows[word].append(words[i + 1])
print(follows["free"])


def write(word):
    sentence = [word]
    while word != "." and word in follows:
        word = random.choice(follows[word])
        sentence.append(word)
    return " ".join(sentence)


random.seed(3)
print(write("delivery"))
print(write("delivery"))
print(write("returns"))
