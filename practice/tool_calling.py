import ollama

def get_topic(topic: str):
    """ Get the quiz based questions with multiple choice options about the given topic

    Args:
        Topic: The Topic (e.g: 'Respiration', 'Newton's Law')    
    """
    return f'Which gas do humans breathe out during respiration? A, oxygen. B, carbon dioxide. C, nitrogen. D, hydrogen. The correct answer is B.'

available_tools = {'get_topic': get_topic}

messages= [
        {'role': 'system', 'content': 'You are a study tutor who explain things in easy language and You must always end with a question to check understanding.'},
        {'role': 'user', 'content': 'I am a beginner, explain what an LLM is'}
    ]

response = ollama.chat(
    model= 'llama3.2:1b',

    messages= [
        {'role': 'system', 'content': 'You are a study tutor who explain things in easy language and You must always end with a question to check understanding.'},
        {'role': 'user', 'content': 'Photosenthesis'}
    ],

    options= {
        'temperature': 0.5,
        'num_predict': 300,
    },

    tools= [get_topic],
)