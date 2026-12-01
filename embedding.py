import numpy as np
import ollama

EMBED_MODEL = "nomic-embed-text"

QUIZ_EXAMPLES = [
    "give me a quiz",
    "test me on this topic",
    "ask me a multiple choice question",
    "I want to practise with questions",
    "check what I have learned",
]

_quiz_vectors = None


def embed(text):
    response = ollama.embed(model=EMBED_MODEL, input=text)
    return np.array(response.embeddings[0])


def cosine(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))


def quiz_score(text):
    global _quiz_vectors
    if _quiz_vectors is None:
        _quiz_vectors = [embed(s) for s in QUIZ_EXAMPLES]
    v = embed(text)
    return max(cosine(v, q) for q in _quiz_vectors)