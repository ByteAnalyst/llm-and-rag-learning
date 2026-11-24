import ollama
from tools import get_topic, available_tools

SYSTEM_MESSAGE = {
    'role': 'system',
    'content': (
        "You are a patient study tutor who explains things in simple language. "
        "Keep explanations to at most five sentences, then end with one short check question. "  
        "Only use the quiz tool when the student clearly asks for a quiz or test. For greetings and normal questions, just reply in words."
        "Show only the question and the four options, and never reveal the correct answer. "
    )
}

def chat(messages):
    full_messages = [SYSTEM_MESSAGE] + messages
    response = ollama.chat(
        model='llama3.2:1b',
        messages=full_messages,
        options={
            'temperature': 0.2,
            'num_predict': 300,
        },
        tools=[get_topic],
    )

    if response.message.tool_calls:
        full_messages.append(response.message)
        for call in response.message.tool_calls:
            func = available_tools[call.function.name]
            result = func(**call.function.arguments)
            print("TOOL RESULT:", result)
            return str(result)

    return response.message.content