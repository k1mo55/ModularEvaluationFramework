from pathlib import Path
from src.ingestion.parsers.docling_parser import DoclingParser

parser = DoclingParser()

document = parser.parse(
    Path("src/data/raw/financebench/3M_2018_10K.pdf")
)

with open("docling_output.txt", "w", encoding="utf-8") as file:
    for page in document.pages:
        file.write(f"\n--- Page {page.page_number} ---\n")
        file.write(page.text)

print("Total pages:", len(document.pages))