import ollama
import streamlit as st
from llm import chat
from tools import current_answer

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

    letter = user_text.strip().upper()
    correct = current_answer.get("letter")

    if correct and letter in ["A", "B", "C", "D"]:
        if letter == correct:
            reply = "Correct! Well done."
        else:
            reply = f"Wrong. The correct answer was {correct}."
        current_answer["letter"] = None
        with st.chat_message("assistant"):
            st.write(reply)
    else:
        with st.chat_message("assistant"):
            reply = st.write_stream(chat(st.session_state.history))

    st.session_state.history.append({"role": "assistant", "content": reply})