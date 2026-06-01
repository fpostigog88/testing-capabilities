# 04 - To-Do List API

A RESTful To-Do API built with FastAPI and SQLite.

## Features

- Full CRUD operations for todo items
- SQLite persistence
- Input validation with Pydantic
- Filter by completion status
- Auto-generated OpenAPI docs at `/docs`

## Setup

```bash
cd 04-todo-api
pip install -r requirements.txt
python main.py
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/todos` | List all todos (filter: `?completed=true/false`) |
| POST | `/todos` | Create a new todo |
| GET | `/todos/{id}` | Get a specific todo |
| PUT | `/todos/{id}` | Update a todo |
| DELETE | `/todos/{id}` | Delete a todo |

## Example Usage

```bash
# Create a todo
curl -X POST "http://localhost:8000/todos" \
  -H "Content-Type: application/json" \
  -d '{"title":"Buy groceries","description":"Milk, eggs, bread"}'

# List all todos
curl "http://localhost:8000/todos"

# Update todo
curl -X PUT "http://localhost:8000/todos/1" \
  -H "Content-Type: application/json" \
  -d '{"completed":true}'

# Delete todo
curl -X DELETE "http://localhost:8000/todos/1"
```

## Project Structure

```
04-todo-api/
├── main.py           # FastAPI application
├── requirements.txt  # Python dependencies
└── README.md         # Documentation
```

## Database Schema

```sql
CREATE TABLE todos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    description TEXT,
    completed INTEGER DEFAULT 0
);
```

## Requirements

- Python 3.8+
- FastAPI 0.109+
- Uvicorn 0.27+
- Pydantic 2.5+
