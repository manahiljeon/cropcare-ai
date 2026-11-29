import os

KB_DIR = os.path.join(os.path.dirname(__file__), "..", "kb")

# bimari ka naam -> kb ki file
KB_FILES = {
    "Yellow Rust": "wheat_rust.txt",
    "Brown Rust": "wheat_rust.txt",
}

def get_kb_text(disease):
    filename = KB_FILES.get(disease)
    if not filename:
        return None
    with open(os.path.join(KB_DIR, filename), encoding="utf-8") as f:
        return f.read()

def get_advice_urdu(disease, severity_level):
    if disease in ("Yellow Rust", "Brown Rust"):
        text = (
            "آپ کی فصل میں گندم کی زنگ کی بیماری پائی گئی ہے۔ "
            "متاثرہ حصوں پر فوراً سفارش کردہ پھپھوندی کش دوا کا سپرے کریں۔ "
            "پروپی کونازول فی ایکڑ دو سو ملی لیٹر، "
            "یا ٹرائی ایڈی مفون فی ایکڑ ایک سو گرام، "
            "یا ایزوکسی سٹروبن اور ڈائی فینوکونازول فی ایکڑ دو سو ملی لیٹر۔ "
            "آخری سپرے اور کٹائی کے درمیان مقررہ وقفہ ضرور رکھیں۔ "
        )
        if severity_level == "Severe":
            text += "بیماری شدید ہے، براہ کرم سپرے سے پہلے محکمہ زراعت سے مشورہ کریں۔"
        return text
    return "اس بیماری کے لیے ابھی معلومات دستیاب نہیں۔ براہ کرم زرعی ماہر سے رجوع کریں۔"

if __name__ == "__main__":
    print(get_kb_text("Yellow Rust"))
    print(get_advice_urdu("Yellow Rust", "Moderate"))