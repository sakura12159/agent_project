import hashlib
from pathlib import Path

from langchain_core.documents import Document
from langchain_community.document_loaders import PyPDFLoader, TextLoader

from .logger import logger

def get_file_md5_hex(file_path: str):
    if not Path(file_path).exists():
        logger.error(f'[获取文件的md5值]{file_path}不存在')
        return ''
    if not Path(file_path).is_file():
        logger.error(f'[获取文件的md5值]{file_path}不是文件路径')
        return ''
    
    md5_obj = hashlib.md5()
    try:
        with open(file_path, 'rb') as f:
            while True:
                chunk = f.read(4096)  # 流式读取，防止爆内存
                if not chunk:
                    break
                md5_obj.update(chunk)
        return md5_obj.hexdigest()
    except Exception as e:
        logger.error(f'[获取文件的md5值]计算文件md5值发生错误')
        raise e
    

def get_files_with_allowed_types(files_path: str, types: list[str]):
    if not Path(files_path).is_dir():
        logger.error(f'[筛选属于允许后缀的文件]{files_path}不是路径')
        return []

    files = []
    for tp in types:
        files.extend(Path(files_path).glob(f'*.{tp}'))
    return files

def read_pdf(file_path: str, password: str | None = None) -> list[Document]:
    return PyPDFLoader(file_path=file_path, password=password).load()

def read_txt(file_path: str) -> list[Document]:
    return TextLoader(file_path=file_path, encoding='utf-8').load()
