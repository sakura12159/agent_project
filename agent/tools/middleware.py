from langchain.agents.middleware import wrap_tool_call, before_model, dynamic_prompt

from utils.logger import logger
from utils.prompt import load_system_prompt, load_report_prompt

@wrap_tool_call
def tool_call_monitor(request, handler):
    logger.info(f'[tool call 监测]执行工具：{request.tool_call["name"]}，传入参数：{request.tool_call["args"]}')

    try:
        res = handler(request)
        logger.info(f'[tool call 监测]工具{request.tool_call["name"]}调用成功')

        if request.tool_call["name"] == 'fill_context_for_report':
            request.runtime.context['report'] = True  # 切换提示词类型

        return res
    except Exception as e:
        logger.error(f'[tool call 监测]工具{request.tool_call["name"]}调用失败，原因：{str(e)}')
        raise e
    
@before_model
def log_before_model(state, runtime):
    logger.info(f'[模型调用前]模型即将调用，有{len(state['messages'])}条历史消息')
    logger.debug(f'[模型调用前]最新一条消息，role = {type(state['messages'][-1]).__name__}，content = {state['messages'][-1].content}')
    return

@dynamic_prompt
def prompt_switcher(request) -> str:
    if request.runtime.context.get('report', False):
        return load_report_prompt()
    
    return load_system_prompt()
