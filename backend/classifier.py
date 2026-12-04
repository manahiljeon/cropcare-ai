import os
import re
import json
import glob
import numpy as np
import cv2

BASE = os.path.join(os.path.dirname(__file__), "..", "ml", "classifier")
_cache = {}

# model ke class naam -> hamari knowledge base wale naam
NAME_MAP = {
    "yellowrust": "Yellow Rust",
    "striperust": "Yellow Rust",
    "brownrust": "Brown Rust",
    "leafrust": "Brown Rust",
}


def _find(pattern):
    files = sorted(glob.glob(os.path.join(BASE, pattern)))
    return files[0] if files else None


def _load(crop):
    if crop in _cache:
        return _cache[crop]
    from tensorflow import keras
    model_path = _find(crop + "_model*.keras")
    classes_path = _find(crop + "_classes*.json")
    if not model_path or not classes_path:
        raise FileNotFoundError("Model files not found for " + crop)

    model = keras.models.load_model(model_path)
    with open(classes_path, encoding="utf-8") as f:
        classes = json.load(f)
    if isinstance(classes, dict):
        classes = [classes[k] for k in sorted(classes, key=lambda x: int(x))]

    h, w = model.input_shape[1], model.input_shape[2]
    names = " ".join(l.name.lower() for l in model.layers[:6])
    scale = not ("rescaling" in names or "preprocess" in names or "normalization" in names)

    _cache[crop] = (model, classes, (w, h), scale)
    return _cache[crop]


def predict_crop(crop, image_bytes):
    model, classes, size, scale = _load(crop)
    arr = np.frombuffer(image_bytes, np.uint8)
    img = cv2.imdecode(arr, cv2.IMREAD_COLOR)
    if img is None:
        return None, 0.0
    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    img = cv2.resize(img, size).astype("float32")
    if scale:
        img = img / 255.0
    probs = model.predict(img[np.newaxis, ...], verbose=0)[0]
    i = int(np.argmax(probs))
    name = classes[i]
    key = re.sub("[^a-z]", "", name.lower())
    return NAME_MAP.get(key, name), float(probs[i])


if __name__ == "__main__":
    import sys
    with open(sys.argv[2], "rb") as f:
        print(predict_crop(sys.argv[1], f.read()))