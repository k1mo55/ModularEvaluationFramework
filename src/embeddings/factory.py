from langchain_core.embeddings import Embeddings
from langchain_huggingface import HuggingFaceEmbeddings


def create_embedding_model(model_name: str, 
                           device: str = "cuda",
                           batch_size: int = 128,normalize: bool = True,query_prefix: str = "",document_prefix: str = ""
                        ) -> Embeddings:
    return HuggingFaceEmbeddings(
        model_name=model_name,
        model_kwargs={
            "device": device
        },
        encode_kwargs={
            "batch_size": batch_size,
            "normalize_embeddings": normalize,
            "prompt": document_prefix
        },
        query_encode_kwargs={
            "normalize_embeddings": normalize,
            "prompt": query_prefix
        }
    )