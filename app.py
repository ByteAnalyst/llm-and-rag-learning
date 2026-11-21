import streamlit as st
from llm import chat

st.title('Study Buddy')

if 'history' not in st.session_state:
    st.session_state.history = []

for msg in st.session_state.history:
    with st.chat_message(msg['role']):
        st.write(msg['content'])

user_text = st.chat_input('Type something...')

if user_text:

    st.session_state.history.append({'role': 'user', 'content': user_text})
    with st.chat_message('user'):
        st.write(user_text)

    response = chat(st.session_state.history)
    reply = response.message.content
    st.session_state.history.append({"role": "assistant", "content": reply})
    with st.chat_message("assistant"):
        st.write(reply)