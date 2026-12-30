# Embeddings: turn text into numbers that capture meaning.
from fastembed import TextEmbedding

model = TextEmbedding(model_name="BAAI/bge-small-en-v1.5", cache_dir="models")

texts = ["My parcel is late.", "Where's my delivery?", "Are you open on Sunday?"]
vectors = list(model.embed(texts))
new = vectors[0]
a = vectors[1]
b = vectors[2]

print(f"{len(new)} numbers")
print(new[:5])
print(f"Difference from a: {abs(new - a).sum():.2f}")
print(f"Difference from b: {abs(new - b).sum():.2f}")
