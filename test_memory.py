
import os
import time
import psutil
from llama_cpp import Llama

process = psutil.Process(os.getpid())

def memory_mb():
    return process.memory_info().rss / (1024 * 1024)

print(f"RAM before loading: {memory_mb():.2f} MB")

llm = Llama(
    model_path="models/qwen2.5-0.5b-instruct-q4_k_m.gguf",
    n_ctx=2048,
    n_threads=4,
    verbose=False
)

print(f"RAM after loading: {memory_mb():.2f} MB")

response = llm("Explain AI inference briefly.", max_tokens=100)

print(f"RAM after inference: {memory_mb():.2f} MB")

input("\nPress Enter to exit...")
