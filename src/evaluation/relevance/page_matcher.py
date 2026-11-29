from src.schema.chunk import DocumentChunk
from src.schema.evaluation import EvaluationSample


class PageRelevanceMatcher:

    
    ## page level evidance if the chunk belongs to the correct page in the evidance
    def is_relevant( self, chunk: DocumentChunk, sample: EvaluationSample ) -> bool:
        for evidence in sample.evidence:
            if (
                chunk.document_id == evidence.document_id
                and evidence.page_number in chunk.page_numbers
            ):
                return True
        return False