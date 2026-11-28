from .base import EvaluationDatasetLoader
from src.schema.evaluation import EvaluationSample, Evidence
from datasets import load_dataset


class FinanceBenchLoader(EvaluationDatasetLoader):

    def load(self) -> list[EvaluationSample]:
        dataset = load_dataset(
            "PatronusAI/financebench",
            split="train"
        )

        result: list[EvaluationSample] = []

        for data in dataset:
            result.append(
                EvaluationSample(
                    query_id=data["financebench_id"],
                    query=data["question"],
                    answer=data["answer"],
                    evidence=[
                        Evidence(
                            document_id=evidence["doc_name"] + ".pdf",
                            page_number=evidence["evidence_page_num"] + 1,
                            text=evidence["evidence_text"]
                        )
                        for evidence in data["evidence"]
                    ],
                    metadata={
                        "company": data["company"],
                        "question_type": data["question_type"]
                    }
                )
            )

        return result