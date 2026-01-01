# API Service

## Setup (mise)

```bash
mise install
```

```bash
cd services/api
python -m venv .venv
source .venv/bin/activate
pip install -e .
uvicorn app.main:app --reload
```

## Tests

```bash
pytest
```
