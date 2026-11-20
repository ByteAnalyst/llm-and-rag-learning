import ollama

response = ollama.chat(
    model='llama3.2:1b',

    messages= [
        {'role': 'system', 'content': 'You are a study tutor who explain things in easy language and You must always end with a question to check understanding.'},
        {'role': 'user', 'content': 'I am a beginner, explain what an LLM is'}
    ],
    options= {
        'temperature': 0.5,
        'num_predict': 300
    }
)

print(response['message']['content'])
print('Token generated:', response['eval_count'])
print('Stop reason:', response['done_reason'])