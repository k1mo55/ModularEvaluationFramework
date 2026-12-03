from pathlib import Path
from experiments.runner import run_experiment
from src.embeddings.factory import create_embedding_model
from src.database.qdrantdb.qdrant_db import QdrantDB
from src.ingestion.chunkers.fixed_size_chunker import FixedSizeChunker


if __name__ == "__main__":

    embeddings = create_embedding_model(
        model_name="BAAI/bge-small-en-v1.5",
        query_prefix="Represent this sentence for searching relevant passages: "
    )

    db = QdrantDB(
        url="http://localhost:6333",
        embeddings=embeddings,
        collection_name="docling_bge_small_fixed_500_50_batch_test"
    )

    chunker = FixedSizeChunker(
        chunk_size=128,
        chunk_overlap=50
    )

    run_experiment(
        experiment_name="docling_bge_small_fixed_500_50_batch_test",
        db=db,
        chunker=chunker,
        corpus_path=Path("src/data/processed/docling"),
        k_values=[1, 5, 10, 20],
        build_index=True
    )