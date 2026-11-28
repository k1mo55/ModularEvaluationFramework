from abc import ABC , abstractmethod
from src.schema.document import ParsedDocument
from src.schema.chunk import DocumentChunk


class DocumentChunker(ABC):
    
    @abstractmethod
    def chunk(self , document: ParsedDocument) -> list[DocumentChunk]:
        pass 
    
    