# Store: put every chunk and its numbers into a Chroma vector database.
import json
from pathlib import Path

import chromadb
import numpy as np

chunks = json.loads(Path("chunks.json").read_text(encoding="utf-8"))
vectors = np.load("vectors.npy")

client = chromadb.PersistentClient(path="chroma")
cosine = {"hnsw": {"space": "cosine"}}
collection = client.get_or_create_collection("policies", configuration=cosine)

ids = []
texts = []
metadatas = []
for i, chunk in enumerate(chunks):
    ids.append(f"chunk-{i}")
    texts.append(chunk["text"])
    metadatas.append({"source": chunk["source"], "section": chunk["section"]})

collection.upsert(ids=ids, documents=texts, metadatas=metadatas, embeddings=vectors)
print(f"Chroma holds {collection.count()} chunks")
