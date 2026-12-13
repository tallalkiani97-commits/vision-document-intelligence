from pathlib import Path
import cv2
import numpy as np

out = Path("outputs")
out.mkdir(exist_ok=True)
data = Path("data")
data.mkdir(exist_ok=True)
canvas = np.full((720, 1100), 248, np.uint8)
lines = ["INVOICE 1042", "Customer: Portfolio Demo", "Item: Computer Vision Review", "Amount: 125.00 USD", "Status: PAID"]
for i, line in enumerate(lines):
    cv2.putText(canvas, line, (80, 130 + i * 90), cv2.FONT_HERSHEY_SIMPLEX, 1.25 if i == 0 else .9, 25, 2, cv2.LINE_AA)
cv2.imwrite(str(data / "sample_invoice.png"), canvas)
print(data / "sample_invoice.png")
