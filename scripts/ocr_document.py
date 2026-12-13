import argparse
from pathlib import Path
import cv2
from vision_doc.preprocess import load_grayscale, deskew, prepare_for_ocr
from vision_doc.ocr import extract_text, draw_boxes

p = argparse.ArgumentParser()
p.add_argument("image")
p.add_argument("--out", default="outputs/ocr_overlay.png")
p.add_argument("--lang", default="eng")
a = p.parse_args()
gray = deskew(load_grayscale(a.image))
ready = prepare_for_ocr(gray)
result = extract_text(ready, a.lang)
Path(a.out).parent.mkdir(parents=True, exist_ok=True)
cv2.imwrite(a.out, draw_boxes(gray, result))
print(result["text"])
print(f"Detected words: {len(result['words'])}")
print(f"Overlay: {a.out}")
