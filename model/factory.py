from abc import ABC, abstractmethod

from langchain_core.language_models.chat_models import BaseChatModel
from langchain_core.embeddings import Embeddings
from langchain_ollama import ChatOllama, OllamaEmbeddings

from utils.config import rag_config

class BaseModelFactory(ABC):
    @abstractmethod
    def get_model(self) -> BaseChatModel | Embeddings:
        pass

class ChatModelFactory(BaseModelFactory):
    def get_model(self) -> BaseChatModel:
        return ChatOllama(model=rag_config['chat_model_name'])
    
class EmbeddingsFactory(BaseModelFactory):
    def get_model(self) -> Embeddings:
        return OllamaEmbeddings(model=rag_config['embedding_model_name'])

chat_model = ChatModelFactory().get_model()
embedding_model = EmbeddingsFactory().get_model()
