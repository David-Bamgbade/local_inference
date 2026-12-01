
import time
from llama_cpp import Llama

llm = Llama(
    model_path="models/qwen2.5-0.5b-instruct-q4_k_m.gguf",
    n_ctx=2048,
    n_threads=4,
    verbose=False
)

prompt = "Explain how AI inference works in 100 words."

start = time.perf_counter()

first_token_time = None
token_count = 0

stream = llm(
    prompt,
    max_tokens=150,
    temperature=0.7,
    stream=True
)

for chunk in stream:
    token = chunk["choices"][0]["text"]

    if first_token_time is None and token:
        first_token_time = time.perf_counter()

    if token:
        token_count += 1
        print(token, end="", flush=True)

end = time.perf_counter()

ttft = first_token_time - start
total_time = end - start
generation_time = end - first_token_time

print("\n\n--- INFERENCE BENCHMARK ---")
print(f"TTFT: {ttft:.3f} seconds")
print(f"Generated tokens: {token_count}")
print(f"Generation time: {generation_time:.3f} seconds")
print(f"Tokens/sec: {token_count / generation_time:.2f}")
print(f"Total latency: {total_time:.3f} seconds")
