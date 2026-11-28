from pydantic import BaseModel


class DocumentChunk(BaseModel):
    chunk_id : str
    document_id: str
    text : str
    page_numbers: list[int]
    chunk_index : int 
       


