from pathlib import Path
from pprint import pprint
import json

from src.database.base import VectorDB
from src.ingestion.chunkers.base import DocumentChunker
from src.ingestion.indexing_pipeline import IndexingPipeline
from src.evaluation.evaluator import RetrievalEvaluator
from src.evaluation.datasets.financebench_loader import FinanceBenchLoader
from src.evaluation.relevance.page_matcher import PageRelevanceMatcher


def run_experiment(
    experiment_name: str,
    db: VectorDB, chunker: DocumentChunker, corpus_path: Path, k_values: list[int], build_index: bool = True 
    ) -> dict:

    db.initialize()

    if build_index:
        pipeline = IndexingPipeline(
            db=db,
            chunker=chunker
        )

        pipeline.run(corpus_path)

    loader = FinanceBenchLoader()
    samples = loader.load()

    evaluator = RetrievalEvaluator(
        db=db,
        matcher=PageRelevanceMatcher()
    )

    result = evaluator.evaluate_dataset(
        samples=samples,
        k_values=k_values
    )

    result["experiment_name"] = experiment_name

    output_dir = Path("results")
    output_dir.mkdir(exist_ok=True)

    output_path = output_dir / f"{experiment_name}.json"

    output_path.write_text(
        json.dumps(result, indent=2),
        encoding="utf-8"
    )

    pprint(result["aggregate_metrics"])

    return result