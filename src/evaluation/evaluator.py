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

        # Identify matched pages for each retrieved it will contain an array of sets [ set()  , {(3m,61)} , set() , etc ]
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
        
    def evaluate_dataset( self, samples: list[EvaluationSample], k_values: list[int] ) -> dict:
        if not samples:
                raise ValueError("Evaluation dataset cannot be empty")

        query_results = []

        for sample in samples:
            result = self.evaluate_query(sample, k_values)
            query_results.append(result)

        total_queries = len(query_results)
        aggregate_metrics = {}

        for k in sorted(set(k_values)):

            aggregate_metrics[k] = {
                "hit_rate": sum(
                    result["metrics"][k]["hit"]
                    for result in query_results
                ) / total_queries,

                "mrr": sum(
                    result["metrics"][k]["rr"]
                    for result in query_results
                ) / total_queries,

                "mean_precision": sum(
                    result["metrics"][k]["precision"]
                    for result in query_results
                ) / total_queries,

                "mean_recall": sum(
                    result["metrics"][k]["recall"]
                    for result in query_results
                ) / total_queries
            }

        return {
            "total_queries": total_queries,
            "aggregate_metrics": aggregate_metrics,
            "query_results": query_results
        }
            