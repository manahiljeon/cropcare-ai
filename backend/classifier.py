import os
import json
import numpy as np
import cv2

BASE = os.path.join(os.path.dirname(__file__), "..", "ml", "classifier")

_model = None
_classes = None
_size = (224, 224)   # (width, height), model se khud update hoga
_scale = True        # agar model ke andar rescaling nahi to /255


def _load():
    global _model, _classes, _size, _scale
    if _model is not None:
        return
    from tensorflow import keras
    _model = keras.models.load_model(os.path.join(BASE, "sugarcane_model.keras"))
    with open(os.path.join(BASE, "sugarcane_classes.json"), encoding="utf-8") as f:
        _classes = json.load(f)
    h, w = _model.input_shape[1], _model.input_shape[2]
    _size = (w, h)
    names = " ".join(l.name.lower() for l in _model.layers[:6])
    _scale = not ("rescaling" in names or "preprocess" in names or "normalization" in names)


def predict_sugarcane(image_bytes):
    _load()
    arr = np.frombuffer(image_bytes, np.uint8)
    img = cv2.imdecode(arr, cv2.IMREAD_COLOR)
    if img is None:
        return None, 0.0
    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    img = cv2.resize(img, _size).astype("float32")
    if _scale:
        img = img / 255.0
    probs = _model.predict(img[np.newaxis, ...], verbose=0)[0]
    i = int(np.argmax(probs))
    return _classes[i], float(probs[i])


if __name__ == "__main__":
    import sys
    with open(sys.argv[1], "rb") as f:
        print(predict_sugarcane(f.read()))
        print("Image size used:", _size, "| scaled by 255:", _scale)