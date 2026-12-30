# Index: turn every chunk into numbers once, and save them.
import json
from pathlib import Path

import numpy as np
from fastembed import TextEmbedding

model = TextEmbedding(model_name="BAAI/bge-small-en-v1.5", cache_dir="models")
chunks = json.loads(Path("chunks.json").read_text(encoding="utf-8"))

texts = []
for chunk in chunks:
    texts.append(chunk["text"])

vectors = np.array(list(model.embed(texts)))
np.save("vectors.npy", vectors)
print(f"Saved {vectors.shape[0]} vectors of {vectors.shape[1]} numbers each")
