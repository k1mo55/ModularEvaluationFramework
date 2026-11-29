from abc import abstractmethod ,ABC
from src.schema.chunk import DocumentChunk

class VectorDB(ABC):
    
    @abstractmethod
    def initialize(self) -> None:
        pass
    
    @abstractmethod
    def add_chunks(self , chunks :list[DocumentChunk] )->None:
        pass
    
    @abstractmethod
    def search( self , query:str , top_k :int = 3 ,  ) -> list[ tuple[DocumentChunk , float] ]:
        pass
    