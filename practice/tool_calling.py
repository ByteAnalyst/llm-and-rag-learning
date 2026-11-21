import ollama

def get_topic(topic: str):
    """ Get the quiz based questions with multiple choice options about the given topic

    Args:
        Topic: The Topic (e.g: 'Respiration', 'Newton's Law')    
    """
    return f'Which gas do humans breathe out during respiration? A, oxygen. B, carbon dioxide. C, nitrogen. D, hydrogen. The correct answer is B.'

available_tools = {'get_topic': get_topic}

messages= [
        {
    'role': 'system',
    'content': (
        "You are a patient study tutor who explains things in simple language. "
        "When the student asks for a quiz, use the quiz tool. "
        "Show only the question and the four options, and never reveal the correct answer. "
        "When the student replies with an option, say clearly whether it is correct or wrong, "
    )
},
        {'role': 'user', 'content': 'Give me a quiz on photosynthesis'}
]

response = ollama.chat(
    model= 'llama3.2:1b',
    messages=messages,
    options= {
        'temperature': 0.5,
        'num_predict': 300,
    },

    tools= [get_topic],
)

if response.message.tool_calls:
    messages.append(response.message)

    for tool in response.message.tool_calls:
        if tool.function.name == 'get_topic':

            result = get_topic(**tool.function.arguments)

        messages.append({
            'role': 'tool',
            'content': str(result),
        })

    final_response = ollama.chat(
        model= 'llama3.2:1b',

        messages= messages
    )

    print(final_response.message.content)
