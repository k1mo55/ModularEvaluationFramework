from pathlib import Path
from src.embeddings.factory import create_embedding_model
from src.database.qdrantdb.qdrant_db import QdrantDB
from src.ingestion.chunkers.fixed_size_chunker import FixedSizeChunker
from src.ingestion.indexing_pipeline import IndexingPipeline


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

chunker = FixedSizeChunker(
    chunk_size=500,
    chunk_overlap=50
)

pipeline = IndexingPipeline(
    db=db,
    chunker=chunker
)

pipeline.run(
    Path("src/data/processed/docling")
)