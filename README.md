# transfer-bucket

Copy all contents from one S3-compatible bucket to another, preserving filenames and folder structure.

## Setup

```bash
uv sync
cp .env.example .env
# Edit .env with your bucket credentials
```

## Usage

```bash
source .env
uv run python main.py
```
