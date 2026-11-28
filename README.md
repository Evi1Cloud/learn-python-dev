# learn-python-dev

## Folders

| Folder | What |
|---|---|
| `assignment-1` | Class `Appointment`, `create_appointment` |
| `assignment-2` | API: `GET /categories`, `GET /categories/{id}` |

## Assignment 1

```bash
cd assignment-1
python3 main.py
```

## Assignment 2

```bash
cd assignment-2
uv venv .venv
source .venv/bin/activate
uv pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

Open:
- http://127.0.0.1:8000/categories
- http://127.0.0.1:8000/categories/1
