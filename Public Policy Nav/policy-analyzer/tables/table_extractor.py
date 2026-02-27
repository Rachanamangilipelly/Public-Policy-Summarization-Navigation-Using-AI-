import camelot
import tempfile
import os

def extract_tables_from_pdf(uploaded_file):
    tables = []

    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        tmp.write(uploaded_file.read())
        pdf_path = tmp.name

    try:
        extracted = camelot.read_pdf(
            pdf_path,
            pages="all",
            flavor="lattice"  # best for bordered tables
        )
        for table in extracted:
            tables.append(table.df)
    except Exception as e:
        print("Table extraction error:", e)

    os.remove(pdf_path)
    return tables
