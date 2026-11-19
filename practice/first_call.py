import ollama

response = ollama.chat(
    model='llama3.2:1b',

    messages= [
        {'role': 'user', 'content': 'Explain LLM in two lines'}
    ],
)

print(response['message']['content'])