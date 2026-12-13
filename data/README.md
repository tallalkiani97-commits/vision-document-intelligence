# Dataset

This repository includes a tiny synthetic invoice image at `data/sample_invoice.png`. It is generated locally by `scripts/make_sample.py`, so it contains no personal or copyrighted document data.

The sample is intended to verify the complete pipeline. It is not large enough for an accuracy claim. For a serious benchmark, add a licensed, labelled document set and record the document types, language, split, and ground-truth transcription.

## Files

- `sample_invoice.png`: synthetic printed invoice-like page.
- `manifest.json`: provenance, dimensions, task, and expected use.

## Recreate the sample

```bash
python scripts/make_sample.py --out data/sample_invoice.png
python scripts/ocr_document.py data/sample_invoice.png
```
