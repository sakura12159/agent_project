from pathlib import Path

from langchain_chroma import Chroma
from langchain_text_splitters import RecursiveCharacterTextSplitter

from model.factory import embedding_model
from utils.config import chroma_config
from utils.file import get_file_md5_hex, get_files_with_allowed_types, read_txt, read_pdf
from utils.path_tool import get_absolute_path
from utils.logger import logger

class VectorStoreService:
    def __init__(self) -> None:
        self.vector_store = Chroma(
            collection_name=chroma_config['collection_name'],
            embedding_function=embedding_model,
            persist_directory=get_absolute_path(chroma_config['persist_directory']),
        )
        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=chroma_config['chunk_size'],
            chunk_overlap=chroma_config['chunk_overlap'],
            separators=chroma_config['separators'],
            length_function=len
        )

    def get_retriever(self):
        return self.vector_store.as_retriever(search_kwargs={'k': chroma_config['k']})
    
    def load_documents(self, **kwargs):
        if not Path(get_absolute_path(chroma_config['md5_hex_file_path'])).exists():
            open(get_absolute_path(chroma_config['md5_hex_file_path']), 'w', encoding='utf-8').close()

        for file in get_files_with_allowed_types(files_path=get_absolute_path(chroma_config['data_path']), types=chroma_config['allowed_knowledge_file_types']):
            md5_hex = get_file_md5_hex(file)
            dup = False
            with open(get_absolute_path(chroma_config['md5_hex_file_path']), 'r', encoding='utf-8') as f:
                for line in f.readlines():
                    if md5_hex == line.strip():
                        dup = True
                        break
            if dup:
                logger.info(f'[添加知识库文档]文件{file}内容已存在')
                continue
            
            with open(get_absolute_path(chroma_config['md5_hex_file_path']), 'a', encoding='utf-8') as f:
                f.write(md5_hex + '\n')
            
            try:
                if file.suffix == '.txt':
                    documents = read_txt(file_path=file)
                elif file.suffix == '.pdf':
                    documents = read_pdf(file_path=file, password=kwargs.get('password', None))
                else:
                    documents = []
                    logger.warning(f'[添加知识库文档]文件{file}有不合理的格式')
                
                documents = self.splitter.split_documents(documents)
                if not documents:
                    logger.warning(f'[添加知识库文档]文件{file}没有可添加的文档')
                    continue

                self.vector_store.add_documents(documents)
                logger.info(f'[添加知识库文档]文件{file}添加成功')
            except Exception as e:
                logger.error(f'[添加知识库文档]处理文件{file}时发生错误：{str(e)}')
                raise e
            