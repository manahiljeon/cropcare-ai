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


def _key(s):
    return re.sub("[^a-z]", "", s.lower())


def retrieve(disease, crop="", level="", k=3):
    _load()
    query = f"{crop} {disease} symptoms treatment management prevention {level}"
    q = np.array(list(_state["model"].embed([query])), dtype="float32")
    faiss.normalize_L2(q)
    scores, ids = _state["index"].search(q, min(10, len(_state["records"])))

    hits = []
    for s, i in zip(scores[0], ids[0]):
        if i < 0:
            continue
        r = _state["records"][i]
        hits.append({"score": float(s), "file": r["file"], "title": r["title"], "text": r["text"]})

    # pehle wahi tukre jin ka naam bimari se milta ho, warna sab
    same = [h for h in hits if _key(disease) and _key(disease) in _key(h["title"])]
    return (same or hits)[:k]


if __name__ == "__main__":
    import sys
    disease = sys.argv[1] if len(sys.argv) > 1 else "Yellow Rust"
    crop = sys.argv[2] if len(sys.argv) > 2 else "wheat"
    for h in retrieve(disease, crop):
        print(round(h["score"], 3), h["file"], "|", h["text"][:150], "\n")