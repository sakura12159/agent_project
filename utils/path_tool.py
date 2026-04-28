from pathlib import Path

def get_root_path() -> Path:
    """获取项目的绝对路径"""
    current_file_path = Path(__file__).resolve()
    return current_file_path.parent.parent

def get_absolute_path(file_path: str) -> Path:
    return get_root_path() / file_path
