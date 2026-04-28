from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate

from .vector_store import VectorStoreService
from utils.prompt import load_rag_prompt
from model.factory import chat_model

class RagService:
    def __init__(self) -> None:
        self.vector_store = VectorStoreService()
        self.retriever = self.vector_store.get_retriever()
        self.template = load_rag_prompt()
        self.prompt_template = PromptTemplate.from_template(self.template)
        self.chat_model = chat_model
        self.chain = self._get_chain()

    def _get_chain(self):
        chain = self.prompt_template | self.chat_model | StrOutputParser()
        return chain
    
    def rag_summarize(self, query: str):
        """对应 rag_prompt 中需要的占位符名称"""
        reference = []
        for i, document in enumerate(self.retriever.invoke(query), 1):
            reference.append(f'参考资料{i} | 内容：{document.page_content} | 元数据：{document.metadata}\n')
        reference = '\n'.join(reference)

        return self.chain.invoke(
            {
                'user_input': query,
                'reference': reference,
            }
        )