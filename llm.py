import ollama
from tools import get_topic, available_tools



SYSTEM_MESSAGE = {
    'role': 'system',
    'content': (
        "You are a patient study tutor who explains things in simple language. "
        "When the student asks for a quiz, use the quiz tool. "
        "Show only the question and the four options, and never reveal the correct answer. "
        "When the student replies with an option, say clearly whether it is correct or wrong, "
    )
}

def chat(messages):
    full_messages = [SYSTEM_MESSAGE] + messages

    response = ollama.chat(
        model= 'llama3.2:1b',
        messages= full_messages,
        options= {
            'temperature': 0.5,
            'num_predict': 300,
        },

        tools= [get_topic],
    )

    if response.message.tool_calls:
        full_messages.append(response.message)

        for call in response.message.tool_calls:
            func = available_tools[call.function.name]

            result = func(**call.function.arguments)

            full_messages.append({
                'role': 'tool',
                'content': str(result),
            })

        final_response = ollama.chat(
            model= 'llama3.2:1b',

            messages= full_messages
        )

    return final_response