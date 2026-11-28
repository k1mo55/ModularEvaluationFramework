from .base import DocumentChunker
from src.schema.document import ParsedDocument
from src.schema.chunk import DocumentChunk
from langchain_text_splitters import TokenTextSplitter

class FixedSizeChunker(DocumentChunker):
    def __init__(self , chunk_size :int =500 , chunk_overlap:int = 50 ):
        super().__init__()
        if chunk_size <= 0:
            raise ValueError("Chunk size must be positive")

        if not 0 <= chunk_overlap < chunk_size:
            raise ValueError("Invalid chunk overlap")
        
        self.splitter = TokenTextSplitter(
            chunk_size = chunk_size , 
            chunk_overlap = chunk_overlap
        )
        

    def chunk(self, document :ParsedDocument ) -> list[DocumentChunk] :
        chunks: list[DocumentChunk] = []
        chunk_index = 0

        for page in document.pages:
            for text in self.splitter.split_text(page.text):
                chunks.append(
                    DocumentChunk(
                        chunk_id=f"{document.document_id}_{chunk_index}",
                        document_id=document.document_id,
                        text=text,
                        page_numbers=[page.page_number],
                        chunk_index=chunk_index
                    )
                )
                chunk_index += 1
        return chunks
    