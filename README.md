# 🐍 Python Image Processing API

Image processing API built with Python (FastAPI).

## Tech Stack

- **Framework:** FastAPI
- **Image Processing:** Pillow (PIL)
- **Server:** Uvicorn

## Features

- Image upload
- Resize/thumbnail generation
- Format conversion (JPEG, PNG, WebP)
- Compression optimization

## Performance Goals

- Target: 5k-10k RPS for simple operations
- p99 latency < 200ms
- Memory usage < 300MB

## Getting Started

### Prerequisites

- Python 3.9+
- pip

### Installation

```bash
# Clone the repository
git clone https://github.com/hitzvera/python-image-api.git
cd python-image-api

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Linux/macOS
# or
venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt

# Run
uvicorn main:app --reload
```

### API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/v1/thumbnail` | Generate thumbnail |
| POST | `/api/v1/resize` | Resize image |
| POST | `/api/v1/convert` | Convert format |
| GET | `/health` | Health check |

## Benchmark

```bash
# Install wrk
brew install wrk  # macOS
apt install wrk   # Linux

# Run benchmark
wrk -t12 -c400 -d30s http://localhost:8000/health
```

## License

MIT

---

**Part of Python vs Rust Performance Comparison**
🦀 Rust version: https://github.com/hitzvera/rust-image-api
