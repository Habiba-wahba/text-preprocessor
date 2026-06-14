import unicodedata
import pyarabic.araby as araby

def normalize_unicode(text: str) -> str:
    return unicodedata.normalize("NFC", text)

def normalize_arabic(text: str) -> str:
    text = araby.normalize_alef(text)
    text = araby.normalize_hamza(text)
    text = araby.strip_tashkeel(text)
    text = araby.strip_tatweel(text)
    return text


def normalize_text(text: str, language: str) -> str:
    if language == "en":
        return normalize_unicode(text)
    elif language == "ar":
        return normalize_arabic(text)
    return text
