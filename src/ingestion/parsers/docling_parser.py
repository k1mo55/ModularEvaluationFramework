from .base import DocumentParser
from src.schema.document import ParsedDocument ,DocumentPage
from pathlib import Path
from docling.document_converter import DocumentConverter


class DoclingParser(DocumentParser):
    
    def __init__(self):
        self.converter = DocumentConverter()
        
    
    def parse( self , file_path: Path ) -> ParsedDocument:
        result = self.converter.convert( file_path )
        document = result.document
        pages :list[DocumentPage] = []
        for page_number in sorted(document.pages.keys()):
            pages.append(
                    DocumentPage(
                        page_number= page_number ,
                        text = document.export_to_markdown(
                            page_no=page_number
                        )
                    )
            )
        return ParsedDocument(
            document_id=file_path.name ,
            source=str(file_path) ,
            pages= pages
        )
            
    