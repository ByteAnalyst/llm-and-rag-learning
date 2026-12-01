import ollama
import streamlit as st
from config import MODEL
from tools import get_topic, available_tools
from embeddings import quiz_score

def wants_quiz(messages):
    last = messages[-1]["content"]
    score = quiz_score(last)
    print("QUIZ SCORE:", score)
    return score >= 0.7

MAX_MESSAGES = 10   
BATCH_SIZE = 4     

QUIZ_WORDS = ["quiz", "test me", "mcq", "multiple choice", "question me"]


def wants_quiz(messages):
    last = messages[-1]["content"].lower()
    return any(word in last for word in QUIZ_WORDS)

SYSTEM_MESSAGE = {
    'role': 'system',
    'content': (
    "You are a patient study tutor who explains things in simple language. "
    "Keep explanations to at most five sentences, then end with one short check question. "
    "The check question must be an open question that the student answers in words. "
    "Never give options like A, B, C or D in a check question. "
    "Multiple choice quizzes are made only by the quiz tool, and only when the student asks for a quiz or test. "
    "For greetings and normal questions, just reply in words."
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

    # Only offer the quiz tool when the student actually asks for a quiz
    if wants_quiz(messages):
        response = ollama.chat(
            model=MODEL,
            messages=full_messages,
            options={'temperature': 0.2, 'num_predict': 300},
            tools=[get_topic],
        )
        if response.message.tool_calls:
            for call in response.message.tool_calls:
                func = available_tools[call.function.name]
                result = func(**call.function.arguments)
                print("TOOL RESULT:", result)
                yield str(result)
            return

    # Normal question (or the model skipped the tool): stream the answer, no tool
    stream = ollama.chat(
        model=MODEL,
        messages=full_messages,
        options={'temperature': 0.2, 'num_predict': 300},
        stream=True,
    )
    for chunk in stream:
        yield chunk.message.content