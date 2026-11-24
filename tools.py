import ollama
import re 

current_answer = {"letter": None}

def get_topic(topic: str = "general", **kwargs):
    """
    Get the quiz based questions with multiple choice options about the given topic
    Args:
        Topic: The Topic (e.g: 'Respiration', 'Newton's Law')
    """
    prompt = (
        f"Write one multiple choice question about {topic}. "
        "Give four options labeled A, B, C and D. "
        "The last line must be exactly ANSWER: followed by one letter, and nothing after it. "  # CHANGED
         
        "What is the colour of sky?\n"
        "A. Blue\n"
        "B. Purple\n"
        "C. Red\n"
        "D. Green\n"
        "ANSWER: A"
        "Remember: the last line must be ANSWER: and one letter.\n"
    )

    for attempt in range(3):  
        response = ollama.chat(
            model="llama3.2:1b",
            messages=[{"role": "user", "content": prompt}],
            options={"temperature": 0.3},
        )
        text = response.message.content
        print("MODEL OUTPUT:", text)
    
        match = re.search(r"answer:\s*\**\s*([A-Da-d])\b", text, re.IGNORECASE)
        if match:
            current_answer["letter"] = match.group(1).upper()
            question = text[:match.start()]  
            return f'{question.strip()} \n Reply with A, B, C or D.'

    current_answer["letter"] = None
    return "Sorry, I couldn't make a quiz this time. Please ask again."  

available_tools = {'get_topic': get_topic}