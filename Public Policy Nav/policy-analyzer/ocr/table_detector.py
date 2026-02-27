import pytesseract
from pytesseract import Output
import pandas as pd
from PIL import Image

def detect_tables(image: Image.Image):
    """
    Detects table-like structures using OCR bounding boxes.
    Returns extracted table data as DataFrame (best-effort).
    """

    data = pytesseract.image_to_data(image, output_type=Output.DICT)

    rows = []
    current_row = []
    last_top = None

    for i in range(len(data["text"])):
        text = data["text"][i].strip()
        if not text:
            continue

        top = data["top"][i]

        # New row detection based on Y-axis shift
        if last_top is not None and abs(top - last_top) > 15:
            rows.append(current_row)
            current_row = []

        current_row.append(text)
        last_top = top

    if current_row:
        rows.append(current_row)

    if not rows:
        return None

    # Normalize rows
    max_len = max(len(r) for r in rows)
    normalized = [r + [""] * (max_len - len(r)) for r in rows]

    return pd.DataFrame(normalized)
