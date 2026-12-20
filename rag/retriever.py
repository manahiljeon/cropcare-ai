import os
import re
import json
import numpy as np
import faiss
from fastembed import TextEmbedding

HERE = os.path.dirname(os.path.abspath(__file__))
EMB_MODEL = "BAAI/bge-small-en-v1.5"
_state = {}


def _load():
    if _state:
        return
    _state["index"] = faiss.read_index(os.path.join(HERE, "index.faiss"))
    with open(os.path.join(HERE, "chunks.json"), encoding="utf-8") as f:
        _state["records"] = json.load(f)
    _state["model"] = TextEmbedding(model_name=EMB_MODEL)


def retrieve(disease, crop="", level="", k=3, file=None):
    _load()
    query = f"{crop} {disease} symptoms treatment management prevention {level}"
    q = np.array(list(_state["model"].embed([query])), dtype="float32")
    faiss.normalize_L2(q)
    n = len(_state["records"])
    scores, ids = _state["index"].search(q, n)

    hits = []
    for s, i in zip(scores[0], ids[0]):
        if i < 0:
            continue
        r = _state["records"][i]
        if file and r["file"] != file:
            continue
        hits.append({"score": float(s), "file": r["file"], "title": r["title"], "text": r["text"]})
    return hits[:k]


if __name__ == "__main__":
    import sys
    disease = sys.argv[1] if len(sys.argv) > 1 else "Yellow Rust"
    crop = sys.argv[2] if len(sys.argv) > 2 else "wheat"
    for h in retrieve(disease, crop):
        print(round(h["score"], 3), h["file"], "|", h["text"][:150], "\n")