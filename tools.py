import ollama
import re 
from config import MODEL

current_answer = {"letter": None}

def verify_quiz(question_text, letter):
    check_prompt = (
    "Answer this multiple choice question. "
    "Reply with only one letter: A, B, C or D. "
    "If none of the options is correct, or more than one is correct, reply with X.\n\n"
    + question_text
)
    response = ollama.chat(
        model=MODEL,
        messages=[{"role": "user", "content": check_prompt}],
        options={"temperature": 0},
    )
    match = re.search(r"\b([A-Da-d])\b", response.message.content)
    if not match:
        return False
    return match.group(1).upper() == letter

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
        "ANSWER: A\n"
        "Exactly one option must be clearly correct and the other three clearly wrong. "
        "Do not use options that could all be partly true. "
        "Remember: the last line must be ANSWER: and one letter.\n"
        
    )

    for attempt in range(3):  
        response = ollama.chat(
            model=MODEL,
            messages=[{"role": "user", "content": prompt}],
            options={"temperature": 0.3},
        )
        text = response.message.content
        print("MODEL OUTPUT:", text)
    
        match = re.search(r"answer:\s*\**\s*([A-Da-d])\b", text, re.IGNORECASE)
        if match:
            letter = match.group(1).upper()
            question = text[:match.start()].strip()
            if verify_quiz(question, letter):
                current_answer["letter"] = letter
                question_text = question.replace("\n", "  \n")
                return f'{question_text}\n\nReply with A, B, C or D.'
    current_answer["letter"] = None
    return "Sorry, I couldn't make a quiz this time. Please ask again."  

available_tools = {'get_topic': get_topic}