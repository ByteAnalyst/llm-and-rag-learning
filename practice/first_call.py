import ollama

response = ollama.chat(
    model='llama3.2:3b',

    messages= [
        {'role': 'user', 'content': 'Explain LLM in two lines'}
    ],
)

print(response['message']['content'])