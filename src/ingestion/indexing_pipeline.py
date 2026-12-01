from .chunkers.base import DocumentChunker
from src.database.base import VectorDB
from pathlib import Path
from src.schema.document import ParsedDocument , DocumentPage
class IndexingPipeline():
    

    
    def __init__(self , chunker:DocumentChunker , db : VectorDB ):
        self.chunker = chunker
        self.db = db
    
    
    def run(self, corpus_path: Path) -> None:
        files = sorted(corpus_path.glob("*.json"))
        total_chunks = 0
        for i, path in enumerate(files, start=1):

            document = ParsedDocument.model_validate_json(
                path.read_text(encoding="utf-8")
            )

            chunks = self.chunker.chunk(document)

            self.db.add_chunks(chunks)

            total_chunks += len(chunks)

            print(
                f"[{i}/{len(files)}] "
                f"Indexed {document.document_id} "
                f"with {len(chunks)} chunks"
            )

        print(f"Total indexed chunks: {total_chunks}")
            
            
