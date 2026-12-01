# AI Inference Benchmark Results

## Benchmark — 2026-12-01 11:00:28 W. Central Africa Standard Time

### Model Configuration

| Metric | Value |
|---|---|
| Model | qwen2.5-0.5b-instruct-q4_k_m.gguf |
| Quantization | Q4_K_M |
| Model size | 468.64 MB |
| Context window | 2048 |
| CPU threads | 4 |
| Maximum tokens | 150 |

### Memory Usage

| Stage | RAM |
|---|---:|
| Before loading | 36.91 MB |
| After loading | 174.08 MB |
| After inference | 525.25 MB |
| Loading increase | 137.16 MB |
| Inference increase | 351.18 MB |

### Inference Performance

| Metric | Result |
|---|---:|
| TTFT | 0.274 seconds |
| Generated chunks | 106 |
| Generation time | 6.444 seconds |
| Tokens/sec (approx.) | 16.45 |
| Total latency | 6.719 seconds |

---

## Benchmark - 2026-12-01 11:05:11

| Metric | Result |
|---|---:|
| Model | qwen2.5-0.5b-instruct-q4_k_m.gguf |
| Context size | 2048 |
| CPU threads | 4 |
| Maximum output | 150 |
| Model loading time | 0.97s |
| RAM before loading | 36.92 MB |
| RAM after loading | 173.73 MB |
| RAM after inference | 525.00 MB |
| TTFT | 0.577s |
| Stream chunks | 106 |
| Generation time | 6.31s |
| Approx. chunks/sec | 16.81 |
| Total latency | 6.88s |

---
