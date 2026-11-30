from src.database.base import VectorDB
from .relevance.page_matcher import PageRelevanceMatcher
from src.schema.evaluation import EvaluationSample
from src.evaluation.metrics.ranking import Ranking

class RetrievalEvaluator:
    
    def __init__(self , db:VectorDB  , matcher: PageRelevanceMatcher ):
        self.db = db
        self.matcher= matcher
        
    def evaluate_query(self , sample: EvaluationSample , k_values:list[int] ) -> dict:
        results = self.db.search(sample.query, max(k_values))
        # Extract unique ground-truth pages
        ground_truth_pages = {
            (evidence.document_id, evidence.page_number)
            for evidence in sample.evidence
        }

        # Identify matched pages for each retrieved chunk
        matched_pages = [
            self.matcher.get_matched_pages(chunk, sample)
            for chunk, score in results
        ]

        # Convert matched pages into binary relevance
        relevance = [
            bool(pages) for pages in matched_pages
        ]
        
        metrics = {}
        for k in sorted(k_values):
            metrics[k] = {
                "hit": Ranking.hit_at_k(relevance, k),
                "rr": Ranking.reciprocal_rank_at_k(relevance, k),
                "precision": Ranking.precision_at_k(relevance, k),
                "recall": Ranking.recall_at_k(
                    matched_pages,
                    ground_truth_pages,
                    k
                )
            }

        return {
            "query_id": sample.query_id,
            "metrics": metrics
        }
