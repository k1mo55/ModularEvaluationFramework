from src.embeddings.factory import create_embedding_model
from src.database.qdrantdb.qdrant_db import QdrantDB
from pathlib import Path
from src.ingestion.parsers.pypdf_parser import PypdfParser
from src.ingestion.chunkers.fixed_size_chunker import FixedSizeChunker
from src.evaluation.relevance.page_matcher import PageRelevanceMatcher
from src.evaluation.metrics.ranking import Ranking

embedding_model = create_embedding_model(
    model_name="BAAI/bge-small-en-v1.5",
    query_prefix="Represent this sentence for searching relevant passages: "
)

db = QdrantDB(
    url="http://localhost:6333",
    embeddings=embedding_model,
    collection_name="financebench_baseline",
)

db.initialize()
# parser = PypdfParser()

# chunker = FixedSizeChunker(
#     chunk_size=500,
#     chunk_overlap=50
# )

# document = parser.parse(
#     Path("src/data/raw/financebench/3M_2018_10K.pdf")
# )

# chunks = chunker.chunk(document)

# # Temporary debugging code
# for chunk in chunks:
#     if 60 in chunk.page_numbers:
#         print("Chunk ID:", chunk.chunk_id)
#         print(chunk.text)
#         print("-" * 60)


from src.evaluation.datasets.financebench_loader import FinanceBenchLoader

loader = FinanceBenchLoader()
samples = loader.load()

sample = samples[0]

query = (
    "What is the FY2018 capital expenditure amount "
    "(in USD millions) for 3M? Give a response to the "
    "question by relying on the details shown in the "
    "cash flow statement."
)

results = db.search(query, top_k=20)

matcher = PageRelevanceMatcher()
relevance = [
    matcher.is_relevant(chunk, sample)
    for chunk, score in results
]

print("reciprocal_rank_at_k@1:", Ranking.reciprocal_rank_at_k(relevance, 1))
print("reciprocal_rank_at_k@5:",  Ranking.reciprocal_rank_at_k(relevance, 5))
print("reciprocal_rank_at_k@10:",  Ranking.reciprocal_rank_at_k(relevance, 10))
print("reciprocal_rank_at_k@20:",  Ranking.reciprocal_rank_at_k(relevance, 20))