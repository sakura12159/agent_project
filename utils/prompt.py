from .logger import logger
from .path_tool import get_absolute_path
from .config import prompt_config

def _load_prompt(name: str):
    try:
        prompt_path = get_absolute_path(prompt_config[f'{name}_prompt_path'])
    except KeyError as e:
        logger.error(f'[加载提示词模板]prompt.yml中没有{name}_prompt_path')
        raise e
    
    try:
        with open(prompt_path, 'r', encoding='utf-8') as f:
            prompt = f.read()
        return prompt
    except Exception as e:
        logger.error(f'[加载提示词模板]解析{name}提示词出错：{str(e)}')
        raise e

def load_system_prompt():
    return _load_prompt('system')

def load_rag_prompt():
    return _load_prompt('rag')

def load_report_prompt():
    return _load_prompt('report')
