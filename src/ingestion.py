
from pathlib import Path
from pypdf import PdfReader

# Locate the data folder
data_folder = Path(__file__).resolve().parent.parent / "data"

# Find the PDF file
pdf_files = list(data_folder.glob("*.pdf"))

if not pdf_files:
    print("No PDF file found in the data folder.")

else:
    pdf_path = pdf_files[0]

    # Load the PDF
    reader = PdfReader(str(pdf_path))

    print("PDF Name:", pdf_path.name)
    print("Total Pages:", len(reader.pages))

    # Extract text from every page
    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""

        print(f"\n--- Page {page_number} ---")
        print(text)
