import random
from pathlib import Path

from langchain_core.tools import tool

from rag.rag_service import RagService
from utils.path_tool import get_absolute_path
from utils.config import agent_config
from utils.logger import logger

rag = RagService()
user_ids = [f'10{x:02}' for x in range(1, 11)]
monthes = [f'{x}' for x in range(1, 13)]
external_data = {}

@tool(description='从向量存储中检索参考资料')
def rag_summarize(query: str) -> str:
    return rag.rag_summarize(query=query)

@tool(description='获取指定城市的天气信息，以字符串的格式返回')
def get_weather(city: str) -> str:
    return f'城市{city}为晴天，气温26摄氏度，空气湿度50%，南风3级，AQI为21，最近6小时降雨概率极低'

@tool(description='获取用户所在的城市名称，以字符串的格式返回')
def get_user_location() -> str:
    return random.choice(['大连', '青岛', '广州'])

@tool(description='获取用户的id，以字符串的格式返回')
def get_user_id() -> str:
    return random.choice(user_ids)

@tool(description='获取当前月份，以字符串的格式返回')
def get_current_month():
    return random.choice(monthes)

def _load_external_data() -> None:
    external_data_path = get_absolute_path(agent_config['external_data_path'])
    if not Path(external_data_path).exists():
        logger.error(f'[读取外部数据文件]外部数据文件{external_data_path}不存在')
        raise FileNotFoundError

    replace_func = lambda x: x.replace('"', '')
    with open(external_data_path, 'r', encoding='utf-8') as f:
        for line in f.readlines()[1:]:
            data = line.strip().split(',')  # .csv 格式

            user_id, feature, efficiency, consumables, comparison, time = map(replace_func, (x for x in data))
            if user_id not in external_data:
                external_data[user_id] = {}

            external_data[user_id][time] = {
                '特征': feature,
                '清洁效率': efficiency,
                '耗材': consumables,
                '对比': comparison
            }

@tool(description='从外部数据文件获取指定用户在指定月份的使用记录，以字符串格式返回，如果没有匹配结果则返回空字符串')
def fetch_external_data(user_id: str, month: str):
    _load_external_data()

    try:
        return external_data[user_id][month]
    except KeyError:
        logger.warning(f'[检索用户某月份使用记录]未检索到用户{user_id}在{month}月的使用记录')
        return ''

@tool(description='无入参，无返回值，调用后触发中间件自动为报告生成的场景动态注入上下文，为后续提示词切换提供上下文信息')
def fill_context_for_report():
    return
