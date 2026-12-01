# Local Inference

A hands-on project for exploring local AI inference, model performance, memory consumption, and latency using Python, llama.cpp, and GGUF models.

## Technology Stack

- Python 3.13+
- uv — Python project and dependency manager
- llama.cpp — Local LLM inference engine
- llama-cpp-python — Python bindings for llama.cpp
- Hugging Face Hub — Model downloads
- psutil — System and process memory monitoring

## Requirements

Install the following before starting:

- Git
- Python 3.13 or newer
- uv

### Install uv (Windows)

Open PowerShell and run:

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Restart PowerShell and verify:

```powershell
uv --version
```

## Getting Started

### 1. Clone the repository

```powershell
git clone https://github.com/David-Bamgbade/local_inference.git
cd local_inference
```

### 2. Install dependencies

```powershell
uv sync
```

This automatically creates the virtual environment and installs the dependencies specified in `pyproject.toml` and `uv.lock`.

### 3. Download the model

The model weights are not included in this repository.

Download the Qwen2.5-0.5B-Instruct GGUF model:

```powershell
uv run hf download Qwen/Qwen2.5-0.5B-Instruct-GGUF qwen2.5-0.5b-instruct-q4_k_m.gguf --local-dir models
```

The downloaded model should be located at:

```text
models/qwen2.5-0.5b-instruct-q4_k_m.gguf
```

### 4. Run inference

```powershell
uv run python test_inference.py
```

### 5. Run memory benchmarking

```powershell
uv run python test_memory.py
```

### 6. Run performance benchmarking

```powershell
uv run python benchmark.py
```

Results are appended to `benchmark_results.md`.

## Changing Context Size

You can experiment with different context window sizes using PowerShell.

```powershell
$env:CONTEXT_SIZE="512"
uv run python benchmark.py
```

Other examples:

```powershell
$env:CONTEXT_SIZE="1024"
uv run python benchmark.py

$env:CONTEXT_SIZE="2048"
uv run python benchmark.py

$env:CONTEXT_SIZE="4096"
uv run python benchmark.py
```

## Project Structure

```text
local_inference/
├── models/
│   └── qwen2.5-0.5b-instruct-q4_k_m.gguf
├── src/
│   └── inference/
│       └── __init__.py
├── benchmark.py
├── test_inference.py
├── test_memory.py
├── benchmark_results.md
├── pyproject.toml
├── uv.lock
└── README.md
```

## Important Notes

- The `models/` directory is excluded from GitHub because model files can be large.
- Download the model separately after installing dependencies.
- The `.venv/` directory is generated locally by uv.
- `uv.lock` records resolved dependency versions for reproducible installations.
- Performance results depend on CPU, RAM, operating system, and runtime configuration.
- The project currently demonstrates CPU-based inference.

## License

Add a license before redistributing this project.
