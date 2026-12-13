# Vision Document Intelligence

An auditable document-image pipeline that deskews and binarizes scanned pages, sends the result to optional Tesseract OCR, and exports word-level boxes for review.

## Why this project

Document processing is a practical Computer Vision workflow. The useful engineering problem is not only calling OCR. It is improving the input image, preserving coordinates, exposing confidence, and making failures easy to inspect.

## Case study

**Problem:** Scanned documents often contain skew, noise, uneven lighting, and layout variation.

**Approach:** The pipeline loads a grayscale image, estimates skew from foreground pixels, applies median filtering and CLAHE contrast normalization, performs adaptive thresholding, and optionally calls Tesseract through a small adapter.

**Result:** The command produces extracted text, word-level confidence values, bounding boxes, and a visual overlay. Each stage is independently testable.

## Run it locally

Run these commands in a terminal after cloning the repository. You need Python 3.10+, Git, and `pip`.

```bash
git clone https://github.com/tallalkiani97-commits/vision-document-intelligence.git
cd vision-document-intelligence
```

### Windows PowerShell

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
python scripts/make_sample.py
python scripts/ocr_document.py data/sample_invoice.png
pytest -q
```

### macOS/Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
python scripts/make_sample.py
python scripts/ocr_document.py data/sample_invoice.png
pytest -q
```

The preprocessing tests run without Tesseract. Install the Tesseract binary before running OCR; see the [Tesseract installation documentation](https://tesseract-ocr.github.io/tessdoc/Installation.html).

## Included dataset

A small synthetic fixture is committed under [`data/`](data/). See [`data/README.md`](data/README.md) and [`data/manifest.json`](data/manifest.json) for provenance and reproduction instructions. It is included for reproducible smoke tests, not for accuracy claims.

## Architecture

```text
image → grayscale → deskew → denoise/contrast → adaptive threshold → OCR → boxes + text
```

## Engineering decisions

- **Preprocessing is explicit:** image quality changes are inspectable instead of hidden in a single call.
- **OCR is optional:** preprocessing tests run without the Tesseract binary.
- **Output is reviewable:** the CLI writes an overlay and exposes confidence rather than returning only a string.

## Evaluation plan

The repository includes unit tests for preprocessing. A production evaluation would use a labelled document set and report character error rate, word error rate, field-level accuracy, and failure cases by document type.

## Limitations

The current pipeline is a baseline for printed Latin-script documents. It does not yet handle tables, handwriting, multilingual language selection, document layout parsing, or privacy controls for sensitive files.

## Sources

See [RESEARCH.md](RESEARCH.md) for the decision record and primary documentation.

## Stack

Python · OpenCV · NumPy · Tesseract OCR · pytest
