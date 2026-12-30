# Search with Chroma: the closest policy chunks, from a vector database.
import chromadb
from fastembed import TextEmbedding

model = TextEmbedding(model_name="BAAI/bge-small-en-v1.5", cache_dir="models")
client = chromadb.PersistentClient(path="chroma")
collection = client.get_collection("policies")


def search(question, where=None):
    question_vector = list(model.embed([question]))[0]
    found = collection.query(query_embeddings=[question_vector], n_results=3, where=where)
    results = []
    for i in range(len(found["ids"][0])):
        meta = found["metadatas"][0][i]
        chunk = {"source": meta["source"], "section": meta["section"]}
        chunk["text"] = found["documents"][0][i]
        score = 1 - found["distances"][0][i]
        results.append((score, chunk))
    return results


def show(results):
    for score, chunk in results:
        print(f"  {score:.2f}  {chunk['source']} > {chunk['section']}")


if __name__ == "__main__":
    question = "I bought the wrong size. Can I swap it?"
    print("All policies:")
    show(search(question))
    print("Only returns.md:")
    show(search(question, where={"source": "returns.md"}))
