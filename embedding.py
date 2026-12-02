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
    # Direction only, range -1 to 1, higher = more similar.
    # Safe default, works even if vectors are not normalised.
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))


def dot_product(a, b):
    # Direction and length, no fixed range, higher = more similar.
    # Same ranking as cosine if the vectors are normalised.
    return np.dot(a, b)


def euclidean(a, b):
    # Straight-line distance, 0 = identical, LOWER = more similar.
    return np.linalg.norm(a - b)


def quiz_score(text):
    global _quiz_vectors
    if _quiz_vectors is None:
        _quiz_vectors = [embed(s) for s in QUIZ_EXAMPLES]
    v = embed(text)
    # Cosine is the active metric.
    return max(cosine(v, q) for q in _quiz_vectors)