# Chunks: split Larkvale's policies into small pieces, each with its source.
import json
from pathlib import Path

POLICIES = Path("policies")
MAX_WORDS = 100
OVERLAP = 20


def split_sections(text):
    sections = []
    for part in text.split("\n## ")[1:]:
        title, _, body = part.partition("\n")
        sections.append((title, body.strip()))
    return sections


def split_long(body):
    words = body.split()
    pieces = []
    for start in range(0, len(words), MAX_WORDS - OVERLAP):
        pieces.append(" ".join(words[start:start + MAX_WORDS]))
        if start + MAX_WORDS >= len(words):
            break
    return pieces


if __name__ == "__main__":
    chunks = []
    for path in sorted(POLICIES.glob("*.md")):
        text = path.read_text(encoding="utf-8")
        for section, body in split_sections(text):
            for piece in split_long(body):
                chunks.append({"source": path.name, "section": section, "text": piece})
                print(f"{path.name} > {section}: {len(piece.split())} words")
    Path("chunks.json").write_text(json.dumps(chunks, indent=2), encoding="utf-8")
    print(f"Saved {len(chunks)} chunks")
