from src.embeddings.factory import create_embedding_model
from src.database.qdrantdb.qdrant_db import QdrantDB
from src.evaluation.relevance.page_matcher import PageRelevanceMatcher
from src.evaluation.metrics.ranking import Ranking
from src.evaluation.datasets.financebench_loader import FinanceBenchLoader

embedding_model = create_embedding_model(
    model_name="BAAI/bge-small-en-v1.5",
    query_prefix="Represent this sentence for searching relevant passages: "
)

db = QdrantDB(
    url="http://localhost:6333",
    embeddings=embedding_model,
    collection_name="financebench_baseline"
)

db.initialize()

# Load evaluation dataset
loader = FinanceBenchLoader()
samples = loader.load()

sample = samples[0]

results = db.search(sample.query, top_k=20)

matcher = PageRelevanceMatcher()

# Extract unique ground-truth pages
ground_truth_pages = {
    (evidence.document_id, evidence.page_number)
    for evidence in sample.evidence
}

# Identify matched pages for each retrieved chunk
matched_pages = [
    matcher.get_matched_pages(chunk, sample)
    for chunk, score in results
]

# Convert matched pages into binary relevance
relevance = [
    bool(pages) for pages in matched_pages
]

# Calculate metrics
print("Query:", sample.query)
print("Ground truth:", ground_truth_pages)
print("Relevance:", relevance)

for k in [1, 5, 10, 20]:
    print(f"\n--- Metrics @ {k} ---")

    print("Hit:", Ranking.hit_at_k(relevance, k))

    print("RR:", Ranking.reciprocal_rank_at_k(relevance, k))

    print("Precision:", Ranking.precision_at_k(relevance, k))

    print("Recall:", Ranking.recall_at_k(
        matched_pages,
        ground_truth_pages,
        k
    ))