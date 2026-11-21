import ollama

response = ollama.chat(
    model='llama3.2:1b',
    messages=[{'role': 'user', 'content': 'Explain Python generators in two sentences.'}]
)

INPUT_PRICE = 3
OUTPUT_PRICE = 15

input_tokens = response.get('prompt_eval_count', 0)
output_tokens = response.get('eval_count', 0)
total_tokens = input_tokens + output_tokens

input_cost = (input_tokens / 1_000_000) * INPUT_PRICE
output_cost = (output_tokens / 1_000_000) * OUTPUT_PRICE
total_cost = input_cost + output_cost

print('Input Tokens:', input_tokens)
print('Output Tokens:', output_tokens)
print('Total Tokens:', total_tokens)
print(f'Estimated cost: ${total_cost:.6f}')