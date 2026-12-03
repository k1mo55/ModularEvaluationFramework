from src.database.base import VectorDB
from src.schema.chunk import DocumentChunk
from langchain_qdrant import QdrantVectorStore
from qdrant_client.models import Distance, VectorParams
from langchain_core.embeddings import Embeddings
from qdrant_client import QdrantClient
from langchain_core.documents import Document
from uuid import uuid5, NAMESPACE_URL


class QdrantDB(VectorDB):
    def __init__(self , url:str , embeddings : Embeddings , collection_name:str , distance: Distance = Distance.COSINE):
        self.embeddings = embeddings
        self.collection_name = collection_name
        self.distance = distance
        self.client = QdrantClient(
            url = url
        )
        self.vector_store: QdrantVectorStore | None = None
    
    
    def initialize(self) -> None:
        if not self.client.collection_exists(self.collection_name) :
            dimension = len(
                self.embeddings.embed_query("test")
            )
            self.client.create_collection(
                collection_name=self.collection_name,
                vectors_config=VectorParams(
                    size=dimension,
                    distance=self.distance
                )
            )
        self.vector_store = QdrantVectorStore(
            client=self.client,
            collection_name=self.collection_name,
            embedding=self.embeddings,
            distance=self.distance
        )
        
    def add_chunks(self , chunks :list[DocumentChunk] )->None:
        if self.vector_store is None:
            raise RuntimeError("Vector store is not initialized")
        if not chunks:
            return
        ids  , documents = [] , []
        for chunk in chunks: 
            documents.append(
                Document(
                page_content=chunk.text,
                metadata=chunk.model_dump(exclude={"text"})
            )
            )
            ids.append( str(uuid5(NAMESPACE_URL, chunk.chunk_id)) )
        self.vector_store.add_documents(
            documents=documents,
            ids=ids,
            batch_size = 256
        )
                
    
    def search( self , query:str , top_k :int = 3 ,  ) -> list[ tuple[DocumentChunk , float] ]:
        results = self.vector_store.similarity_search_with_score(
            query= query ,
            k = top_k ,
        )
        res = []
        for document , score  in results:
            res.append(
                (
                    DocumentChunk(
                        text=document.page_content,
                        **document.metadata
                        ),
                    score
                )
            )
        return res
        