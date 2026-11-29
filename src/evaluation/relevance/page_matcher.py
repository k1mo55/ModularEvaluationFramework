from src.schema.chunk import DocumentChunk
from src.schema.evaluation import EvaluationSample


class PageRelevanceMatcher:

    
    ## page level evidance if the chunk belongs to the correct page in the evidance
    def is_relevant( self, chunk: DocumentChunk, sample: EvaluationSample ) -> bool:
        return bool(self.get_matched_pages(chunk, sample))
    
    def get_matched_pages(self , chunk:DocumentChunk , sample:EvaluationSample) -> set[tuple[str ,int]]:
            matched_pages = set()
            for evidence in sample.evidence:
                if (
                    chunk.document_id == evidence.document_id
                    and evidence.page_number in chunk.page_numbers
                ):
                    matched_pages.add(
                        (evidence.document_id, evidence.page_number)
                    )

            return matched_pages