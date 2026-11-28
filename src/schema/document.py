from pydantic import BaseModel

class DocumentPage(BaseModel):
    page_number : int
    text: str
    
class ParsedDocument(BaseModel):
    document_id: str
    source: str
    pages : list[ DocumentPage ]
    
