from .base import DocumentParser
from pypdf import PdfReader
from pathlib import Path
from src.schema.document import ParsedDocument, DocumentPage


class PypdfParser(DocumentParser):

    def parse(self, file_path: Path) -> ParsedDocument:
        reader = PdfReader(file_path)
        pages: list[DocumentPage] = []

        for page_number, page in enumerate(reader.pages, start=1):
            pages.append(
                DocumentPage(
                    page_number= page_number,
                    text=page.extract_text() or ""
                )
            )
        return ParsedDocument(
            document_id=file_path.name,
            source=str(file_path),
            pages=pages
        )