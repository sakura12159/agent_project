import time
import streamlit as st

from agent.agent import ReActAgent

st.title('扫地机智能客服')
st.divider()

if 'agent' not in st.session_state:
    st.session_state['agent'] = ReActAgent()

if 'messages' not in st.session_state:
    st.session_state['messages'] = []

for msg in st.session_state['messages']:
    st.chat_message(msg['role']).write(msg['content'])

prompt = st.chat_input()
if prompt:
    st.chat_message('human').write(prompt)
    st.session_state['messages'].append({'role': 'human', 'content': prompt})

    response = None
    with st.spinner('智能客服正在思考中...'):

        def capture_stream_content(stream):
            global response
            for message_content in stream:
                response = message_content
            yield response
            
        response = capture_stream_content(st.session_state['agent'].stream(prompt))
        st.chat_message('ai').write_stream(response)
        st.session_state['messages'].append({'role': 'ai', 'content': response})
