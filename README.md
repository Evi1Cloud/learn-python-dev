# learn-python-dev

## Folders

| Folder | What |
|---|---|
| `assignment-1` | Class `Appointment`, `create_appointment` |
| `assignment-2` | API: `GET /categories`, `GET /categories/{id}` |
| `assignment-3` | SQLAlchemy + SQLite: `GET /masters` |
| `assignment-4` | Pydantic `ServiceCreate`, `POST /services` |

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

## Assignment 3

```bash
cd assignment-3
uv venv .venv
source .venv/bin/activate
uv pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

Open:
- http://127.0.0.1:8000/masters
- http://127.0.0.1:8000/masters?specialization=Парикмахер
- http://127.0.0.1:8000/masters/1

## Assignment 4

```bash
cd assignment-4
uv venv .venv
source .venv/bin/activate
uv pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

Then `POST /services` with JSON body.
