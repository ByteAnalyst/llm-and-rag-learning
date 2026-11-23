import ollama

current_answer = {"letter": None}

def get_topic(topic: str = "general", **kwargs):
    """ Get the quiz based questions with multiple choice options about the given topic

    Args:
        Topic: The Topic (e.g: 'Respiration', 'Newton's Law')    
    """
    prompt = (
        f"Write one multiple choice question about {topic}. "
        "Give four options labeled A, B, C and D. "
        "End with a last line in the form ANSWER: followed by the correct letter."
    )

    response = ollama.chat(
        model="llama3.2:1b",
        messages=[{"role": "user", "content": prompt}],
        options={"temperature": 0.3},
    )
    text = response.message.content


    if "ANSWER:" in text:
        question, answer_part = text.rsplit("ANSWER:", 1)
        current_answer["letter"] = answer_part.strip()[:1].upper()
        return question.strip()

    current_answer["letter"] = None
    return text.strip()
available_tools = {'get_topic': get_topic}