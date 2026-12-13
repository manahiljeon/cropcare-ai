import os
import glob
import json
import numpy as np
import faiss
from fastembed import TextEmbedding

HERE = os.path.dirname(os.path.abspath(__file__))
KB_DIR = os.path.join(HERE, "..", "kb")
EMB_MODEL = "BAAI/bge-small-en-v1.5"


def split_chunks(text, size=90, overlap=20):
    words = text.split()
    chunks, i = [], 0
    while i < len(words):
        chunks.append(" ".join(words[i:i + size]))
        if i + size >= len(words):
            break
        i += size - overlap
    return chunks


def main():
    records = []
    for path in sorted(glob.glob(os.path.join(KB_DIR, "*.txt"))):
        with open(path, encoding="utf-8") as f:
            text = f.read()
        title = ""
        for line in text.splitlines():
            if line.startswith("Disease:"):
                title = line.replace("Disease:", "").strip()
                break
        for c in split_chunks(text):
            records.append({"file": os.path.basename(path), "title": title,
                            "text": (title + ". " + c) if title else c})

    print("Chunks:", len(records))
    model = TextEmbedding(model_name=EMB_MODEL)
    vectors = np.array(list(model.embed([r["text"] for r in records])), dtype="float32")
    faiss.normalize_L2(vectors)
    index = faiss.IndexFlatIP(vectors.shape[1])
    index.add(vectors)

    faiss.write_index(index, os.path.join(HERE, "index.faiss"))
    with open(os.path.join(HERE, "chunks.json"), "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=1)
    print("Saved index.faiss and chunks.json")


if __name__ == "__main__":
    main()