"""Optional Tesseract adapter with structured output."""
from __future__ import annotations
from typing import Any
import cv2

def extract_text(image, lang: str = "eng") -> dict[str, Any]:
    try:
        import pytesseract
    except ImportError as exc:
        raise RuntimeError("Install pytesseract and the Tesseract binary to run OCR") from exc
    data = pytesseract.image_to_data(image, lang=lang, output_type=pytesseract.Output.DICT)
    words = []
    for i, text in enumerate(data["text"]):
        text = text.strip()
        if not text:
            continue
        words.append({"text": text, "confidence": float(data["conf"][i]), "box": [int(data[k][i]) for k in ("left", "top", "width", "height")]})
    return {"text": " ".join(item["text"] for item in words), "words": words}

def draw_boxes(image, result: dict[str, Any]):
    output = cv2.cvtColor(image, cv2.COLOR_GRAY2BGR) if image.ndim == 2 else image.copy()
    for item in result["words"]:
        x, y, w, h = item["box"]
        cv2.rectangle(output, (x, y), (x + w, y + h), (0, 180, 0), 2)
        cv2.putText(output, item["text"], (x, max(15, y - 4)), cv2.FONT_HERSHEY_SIMPLEX, .5, (0, 100, 0), 1, cv2.LINE_AA)
    return output
