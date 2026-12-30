# Search by meaning: find the policy chunks closest to a question.
import json
from pathlib import Path

import numpy as np
from fastembed import TextEmbedding

model = TextEmbedding(model_name="BAAI/bge-small-en-v1.5", cache_dir="models")
chunks = json.loads(Path("chunks.json").read_text(encoding="utf-8"))
vectors = np.load("vectors.npy")


def cosine(a, b):
    dot = np.sum(a * b)
    length_a = np.sqrt(np.sum(a * a))
    length_b = np.sqrt(np.sum(b * b))
    return dot / (length_a * length_b)


def search(question):
    question_vector = list(model.embed([question]))[0]
    scores = []
    for vector in vectors:
        scores.append(cosine(question_vector, vector))
    best = np.argsort(scores)[::-1][:3]
    results = []
    for i in best:
        results.append((scores[i], chunks[i]))
    return results


if __name__ == "__main__":
    while True:
        question = input("Question: ")
        if question == "quit":
            break
        for score, chunk in search(question):
            print(f"  {score:.2f}  {chunk['source']} > {chunk['section']}")
