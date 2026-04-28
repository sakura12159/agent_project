import yaml

from .path_tool import get_absolute_path

def _load_yaml_config(path):
    with open(path, 'r', encoding='utf-8') as f:
        config = yaml.load(f, Loader=yaml.FullLoader)
    return config

def load_rag_config(config_path=get_absolute_path('config/rag.yml')):
    return _load_yaml_config(config_path)

def load_agent_config(config_path=get_absolute_path('config/agent.yml')):
    return _load_yaml_config(config_path)

def load_chroma_config(config_path=get_absolute_path('config/chroma.yml')):
    return _load_yaml_config(config_path)

def load_prompt_config(config_path=get_absolute_path('config/prompt.yml')):
    return _load_yaml_config(config_path)

rag_config = load_rag_config()
agent_config = load_agent_config()
chroma_config = load_chroma_config()
prompt_config = load_prompt_config()
