"""OpenCV preprocessing helpers for document OCR."""
from __future__ import annotations
import cv2
import numpy as np

def load_grayscale(path: str) -> np.ndarray:
    image = cv2.imread(path, cv2.IMREAD_GRAYSCALE)
    if image is None:
        raise FileNotFoundError(f"Could not read image: {path}")
    return image

def deskew(image: np.ndarray) -> np.ndarray:
    """Rotate a document so its foreground text is approximately horizontal."""
    if image.ndim != 2:
        raise ValueError("deskew expects a grayscale image")
    coords = np.column_stack(np.where(image < 245))
    if len(coords) < 20:
        return image.copy()
    angle = cv2.minAreaRect(coords.astype(np.float32))[-1]
    angle = -(90 + angle) if angle < -45 else -angle
    h, w = image.shape
    matrix = cv2.getRotationMatrix2D((w // 2, h // 2), angle, 1.0)
    return cv2.warpAffine(image, matrix, (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)

def prepare_for_ocr(image: np.ndarray) -> np.ndarray:
    """Denoise, normalize contrast, and binarize a grayscale document."""
    if image.ndim != 2:
        raise ValueError("prepare_for_ocr expects a grayscale image")
    denoised = cv2.medianBlur(image, 3)
    normalized = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8)).apply(denoised)
    return cv2.adaptiveThreshold(normalized, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 31, 11)
