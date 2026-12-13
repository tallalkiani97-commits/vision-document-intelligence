import numpy as np
import pytest
from vision_doc.preprocess import deskew, prepare_for_ocr

def test_prepare_returns_binary_image():
    image = np.full((100, 200), 255, np.uint8)
    image[40:60, 30:170] = 0
    result = prepare_for_ocr(image)
    assert result.shape == image.shape
    assert set(np.unique(result)).issubset({0, 255})

def test_invalid_channel_count_is_rejected():
    with pytest.raises(ValueError):
        prepare_for_ocr(np.zeros((20, 20, 3), np.uint8))

def test_deskew_preserves_dimensions():
    image = np.full((80, 120), 255, np.uint8)
    assert deskew(image).shape == image.shape
