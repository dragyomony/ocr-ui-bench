# ocr-ui-bench

Tiny benchmark for OCR on simple Windows UI snippets. Helps compare Tesseract params and preprocessing.

## Data
Place cropped UI images under `data/`. Add a CSV file with the ground truth text.

## Evaluate
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python src/eval.py
```

## Output
CSV report with accuracy and average edit distance.
