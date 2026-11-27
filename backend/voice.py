from gtts import gTTS
import os

def text_to_urdu_audio(text, filename="advice.mp3"):
    os.makedirs("audio", exist_ok=True)
    path = os.path.join("audio", filename)
    gTTS(text=text, lang="ur").save(path)
    return path

if __name__ == "__main__":
    p = text_to_urdu_audio("گندم میں زرد زنگ کی بیماری پائی گئی ہے۔ فوراً زرعی ماہر سے رجوع کریں۔")
    print("Audio saved:", p)