from pathlib import Path
from src.ingestion.parsers.docling_parser import DoclingParser
from src.evaluation.datasets.financebench_loader import FinanceBenchLoader

loader = FinanceBenchLoader()
samples = loader.load()

required_documents = {
    evidence.document_id
    for sample in samples
    for evidence in sample.evidence
}

parser = DoclingParser()

raw_dir = Path("src/data/raw/financebench")
output_dir = Path("src/data/processed/docling")

output_dir.mkdir(parents=True, exist_ok=True)

pdf_files = [
    path for path in raw_dir.rglob("*.pdf")
    if path.name in required_documents
]

for i, path in enumerate(pdf_files, start=1):

    output_path = output_dir / f"{path.stem}.json"

    if output_path.exists():
        print(f"Skipping {path.name}: already parsed")
        continue

    print(f"[{i}/{len(pdf_files)}] Parsing {path.name}")

    document = parser.parse(path)

    output_path.write_text(
        document.model_dump_json(indent=2),
        encoding="utf-8"
    )

print("Corpus preparation completed")