import pytesseract
from PIL import Image
from pdf2image import convert_from_path
from docx import Document
import tempfile
import os

def extract_text(file, poppler_path, lang="eng"):
    text = ""
    name = file.name.lower()

    if name.endswith((".png", ".jpg", ".jpeg")):
        image = Image.open(file)
        text = pytesseract.image_to_string(image, lang=lang)

    elif name.endswith(".pdf"):
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
            tmp.write(file.read())
            tmp_path = tmp.name

        pages = convert_from_path(tmp_path, poppler_path=poppler_path)
        for page in pages:
            text += pytesseract.image_to_string(page, lang=lang)

        os.remove(tmp_path)

    elif name.endswith(".docx"):
        doc = Document(file)
        for para in doc.paragraphs:
            text += para.text + "\n"

    return text.strip()
