from src.embeddings.factory import create_embedding_model
from src.database.qdrantdb.qdrant_db import QdrantDB
from src.evaluation.relevance.page_matcher import PageRelevanceMatcher
from src.evaluation.metrics.ranking import Ranking
from src.evaluation.datasets.financebench_loader import FinanceBenchLoader
from src.ingestion.parsers.docling_parser import DoclingParser
from pathlib import Path
from src.ingestion.chunkers.fixed_size_chunker import FixedSizeChunker
from src.evaluation.evaluator import RetrievalEvaluator
from pprint import pprint



parser = DoclingParser()


embedding_model = create_embedding_model(
    model_name="BAAI/bge-small-en-v1.5",
    query_prefix="Represent this sentence for searching relevant passages: "
)

db = QdrantDB(
    url="http://localhost:6333",
    embeddings=embedding_model,
    collection_name="financebench_docling_baseline"
)

db.initialize()


# # PARSING DOCS !!!
# document = parser.parse(
#     Path("src/data/raw/financebench/3M_2018_10K.pdf")
# )

# chunker = FixedSizeChunker(
#     chunk_size=500,
#     chunk_overlap=50
# )

# chunks = chunker.chunk(document)

# db.add_chunks(chunks)

# print("Indexed chunks:", len(chunks))




# Load evaluation dataset
loader = FinanceBenchLoader()
samples = loader.load()

sample = samples[0]

results = db.search(sample.query, top_k=20)

matcher = PageRelevanceMatcher()

evaluator = RetrievalEvaluator(
    db=db,
    matcher=matcher
)

result = evaluator.evaluate_dataset(
    samples=[samples[0]],
    k_values=[1, 5, 10, 20]
)

pprint(result["aggregate_metrics"])