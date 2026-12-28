
from pathlib import Path
import json
from pypdf import PdfReader
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter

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

    # Extract text and preserve page metadata
    documents = []

    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""

        if text.strip():
            documents.append(
                Document(
                    page_content=text,
                    metadata={
                        "source": pdf_path.name,
                        "page": page_number
                    }
                )
            )

    # Split text into smaller chunks
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    chunks = text_splitter.split_documents(documents)

    # Display chunking results
    print("\nTotal Pages Processed:", len(documents))
    print("Total Chunks Generated:", len(chunks))

    # Display first 3 chunks
    for i, chunk in enumerate(chunks[:3], start=1):
        print(f"\n--- Chunk {i} ---")
        print("Page:", chunk.metadata["page"])
        print("Content:", chunk.page_content)

    # Save chunks for retrieval
    chunks_file = data_folder / "chunks.json"

    with open(chunks_file, "w", encoding="utf-8") as file:
        json.dump(
            [
                {
                    "content": chunk.page_content,
                    "metadata": chunk.metadata
                }
                for chunk in chunks
            ],
            file,
            indent=4,
            ensure_ascii=False
        )

    print("\nChunks saved successfully!")
    print("Saved at:", chunks_file)
