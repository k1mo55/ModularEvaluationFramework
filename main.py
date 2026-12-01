from src.embeddings.factory import create_embedding_model
from src.database.qdrantdb.qdrant_db import QdrantDB
from src.evaluation.datasets.financebench_loader import FinanceBenchLoader
from src.evaluation.relevance.page_matcher import PageRelevanceMatcher
from src.evaluation.evaluator import RetrievalEvaluator
from pprint import pprint
from pathlib import Path
import json


embedding_model = create_embedding_model(
    model_name="BAAI/bge-small-en-v1.5",
    query_prefix="Represent this sentence for searching relevant passages: "
)

db = QdrantDB(
    url="http://localhost:6333",
    embeddings=embedding_model,
    collection_name="docling_bge_small_fixed_500_50"
)

db.initialize()

loader = FinanceBenchLoader()
samples = loader.load()

matcher = PageRelevanceMatcher()

evaluator = RetrievalEvaluator(
    db=db,
    matcher=matcher
)

result = evaluator.evaluate_dataset(
    samples=samples,
    k_values=[1, 5, 10, 20]
)

pprint(result["aggregate_metrics"])

# Save experiment results
output_dir = Path("results")
output_dir.mkdir(exist_ok=True)

output_path = output_dir / "docling_bge_small_fixed_500_50.json"

output_path.write_text(
    json.dumps(result, indent=2),
    encoding="utf-8"
)