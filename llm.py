import ollama
import streamlit as st
from tools import get_topic, available_tools

MODEL = 'llama3.2:1b'
MAX_MESSAGES = 10   
BATCH_SIZE = 4     

SYSTEM_MESSAGE = {
    'role': 'system',
    'content': (
        "You are a patient study tutor who explains things in simple language. "
        "Keep explanations to at most five sentences, then end with one short check question. "
        "Only use the quiz tool when the student clearly asks for a quiz or test. "
        "For greetings and normal questions, just reply in words. "
        "Show only the question and the four options, and never reveal the correct answer. "
    )
}


def get_memory():
    if "memory" not in st.session_state:
        st.session_state.memory = {"summary": "", "covered": 0}
    return st.session_state.memory


def update_summary(messages):
    memory = get_memory()
    old_end = max(0, len(messages) - MAX_MESSAGES)
    new_old = messages[memory["covered"]:old_end]


    if len(new_old) < BATCH_SIZE:
        return memory

    transcript = ""
    for m in new_old:
        transcript += m["role"] + ": " + m["content"] + "\n"

    prompt = (
        "Update this summary of a study conversation. Keep it to at most "
        "four short sentences. Keep the topics discussed and anything the "
        "student found hard.\n\n"
        "Current summary: " + (memory["summary"] or "none") + "\n\n"
        "New messages:\n" + transcript
    )
    response = ollama.chat(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        options={"temperature": 0.2, "num_predict": 150},
    )
    memory["summary"] = response.message.content
    memory["covered"] = old_end
    return memory


def build_messages(messages):
    memory = update_summary(messages)
    full_messages = [SYSTEM_MESSAGE]
    if memory["summary"]:
        full_messages.append({
            "role": "system",
            "content": "Summary of the earlier conversation: " + memory["summary"]
        })

    full_messages += messages[memory["covered"]:]
    return full_messages


def chat(messages):
    full_messages = build_messages(messages)

    # Step 1: quick check, no streaming, tool attached
    response = ollama.chat(
        model=MODEL,
        messages=full_messages,
        options={'temperature': 0.2, 'num_predict': 300},
        tools=[get_topic],
    )

    # Step 2: if the model wants the quiz tool, run it and send the result as one piece
    if response.message.tool_calls:
        for call in response.message.tool_calls:
            func = available_tools[call.function.name]
            result = func(**call.function.arguments)
            print("TOOL RESULT:", result)
            yield str(result)
        return

    # Step 3: normal question, ask again with streaming, no tool
    stream = ollama.chat(
        model=MODEL,
        messages=full_messages,
        options={'temperature': 0.2, 'num_predict': 300},
        stream=True,
    )
    for chunk in stream:
        yield chunk.message.content