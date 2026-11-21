import ollama

def get_topic(topic: str = "general", **kwargs):
    """ Get the quiz based questions with multiple choice options about the given topic

    Args:
        Topic: The Topic (e.g: 'Respiration', 'Newton's Law')    
    """
    return f'Which gas do humans breathe out during respiration? A, oxygen. B, carbon dioxide. C, nitrogen. D, hydrogen. The correct answer is B.'

available_tools = {'get_topic': get_topic}