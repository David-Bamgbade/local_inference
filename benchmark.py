
import os
import time
import psutil

from pathlib import Path
from datetime import datetime
from llama_cpp import Llama


# Configuration
MODEL_PATH = Path("models/qwen2.5-0.5b-instruct-q4_k_m.gguf")
RESULTS_FILE = Path("benchmark_results.md")

CONFIG = {
    "context_size": int(os.getenv("CONTEXT_SIZE", "2048")),
    "cpu_threads": 4,
    "max_tokens": 150,
    "temperature": 0.7,
}

PROMPT = "Explain how AI inference works in simple terms."

process = psutil.Process(os.getpid())


# Measurement functions
def get_ram():
    return process.memory_info().rss / (1024 * 1024)


def benchmark_loading():
    ram_before = get_ram()
    start = time.perf_counter()

    model = Llama(
        model_path=str(MODEL_PATH),
        n_ctx=CONFIG["context_size"],
        n_threads=CONFIG["cpu_threads"],
        verbose=False,
    )

    loading_time = time.perf_counter() - start
    ram_after = get_ram()

    return model, {
        "ram_before": ram_before,
        "ram_after_loading": ram_after,
        "loading_time": loading_time,
    }


def benchmark_generation(model):
    start = time.perf_counter()
    first_token_time = None
    chunks = 0

    stream = model(
        PROMPT,
        max_tokens=CONFIG["max_tokens"],
        temperature=CONFIG["temperature"],
        stream=True,
    )

    for chunk in stream:
        output = chunk["choices"][0]["text"]

        if output:
            if first_token_time is None:
                first_token_time = time.perf_counter()

            chunks += 1
            print(output, end="", flush=True)

    end = time.perf_counter()

    generation_time = end - first_token_time if first_token_time else 0
    total_time = end - start

    return {
        "chunks": chunks,
        "ttft": first_token_time - start if first_token_time else 0,
        "generation_time": generation_time,
        "tokens_per_second_approx": (
            chunks / generation_time if generation_time else 0
        ),
        "total_latency": total_time,
        "ram_after_inference": get_ram(),
    }


# Reporting
def save_results(loading, generation):
    report = f"""
## Benchmark - {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

| Metric | Result |
|---|---:|
| Model | {MODEL_PATH.name} |
| Context size | {CONFIG["context_size"]} |
| CPU threads | {CONFIG["cpu_threads"]} |
| Maximum output | {CONFIG["max_tokens"]} |
| Model loading time | {loading["loading_time"]:.2f}s |
| RAM before loading | {loading["ram_before"]:.2f} MB |
| RAM after loading | {loading["ram_after_loading"]:.2f} MB |
| RAM after inference | {generation["ram_after_inference"]:.2f} MB |
| TTFT | {generation["ttft"]:.3f}s |
| Stream chunks | {generation["chunks"]} |
| Generation time | {generation["generation_time"]:.2f}s |
| Approx. chunks/sec | {generation["tokens_per_second_approx"]:.2f} |
| Total latency | {generation["total_latency"]:.2f}s |

---
"""

    with RESULTS_FILE.open("a", encoding="utf-8") as file:
        file.write(report)

    print("\n\nResults saved to", RESULTS_FILE)


# Main execution
def main():
    print("Loading model...")

    model, loading = benchmark_loading()

    print("\nGenerating response...\n")

    generation = benchmark_generation(model)

    save_results(loading, generation)


if __name__ == "__main__":
    main()
