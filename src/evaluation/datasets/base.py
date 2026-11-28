from abc import ABC , abstractmethod
from src.schema.evaluation import EvaluationSample


class EvaluationDatasetLoader(ABC):
    @abstractmethod
    def load( self ) -> list[EvaluationSample]:
        pass




