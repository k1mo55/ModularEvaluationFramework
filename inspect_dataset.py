from src.evaluation.datasets.financebench_loader import FinanceBenchLoader
from pathlib import Path

loader = FinanceBenchLoader()
samples = loader.load()

# print("Total samples:", len(samples))
# print(samples[0].model_dump_json(indent=2))




required_documents = {
    evidence.document_id
    for sample in samples
    for evidence in sample.evidence
}

available_documents = {
    path.name
    for path in Path("src/data/raw/financebench").glob("*.pdf")
}

missing_documents = required_documents - available_documents

print("Required documents:", len(required_documents))
print("Available documents:", len(available_documents))
print("Missing documents:", missing_documents)