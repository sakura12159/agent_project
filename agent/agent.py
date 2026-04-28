from langchain.agents import create_agent
from langchain_core.messages.human import HumanMessage

from utils.prompt import load_system_prompt
from model.factory import chat_model
from agent.tools.tools import get_weather, get_current_month, get_user_id, get_user_location, rag_summarize, fetch_external_data, fill_context_for_report
from agent.tools.middleware import tool_call_monitor, log_before_model, prompt_switcher

class ReActAgent:
    def __init__(self) -> None:
        self.agent = create_agent(
            model=chat_model,
            system_prompt=load_system_prompt(),
            tools=[
                get_weather, 
                get_current_month, 
                get_user_id, 
                get_user_location, 
                rag_summarize, 
                fetch_external_data, 
                fill_context_for_report
            ],
            middleware=[
                tool_call_monitor, 
                log_before_model, 
                prompt_switcher
            ]
        )

    def stream(self, user_input: str):
        input_dict = {
            'messages': {
                'role': 'user',
                'content': user_input
            }
        }

        for chunk in self.agent.stream(input_dict, context={'report': False}, stream_mode='values'):
            latest_message = chunk['messages'][-1]
            if not isinstance(latest_message, HumanMessage) and latest_message.content:
                yield latest_message.content.strip() + '\n'
        