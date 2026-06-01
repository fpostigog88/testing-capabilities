#!/usr/bin/env python3
"""To-Do List API — FastAPI with SQLite persistence."""

import sqlite3
from typing import List, Optional
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from contextlib import asynccontextmanager

DB_PATH = "todos.db"


class TodoCreate(BaseModel):
    title: str
    description: Optional[str] = None
    completed: bool = False


class TodoUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    completed: Optional[bool] = None


class Todo(BaseModel):
    id: int
    title: str
    description: Optional[str]
    completed: bool

    class Config:
        from_attributes = True


def init_db():
    """Initialize the SQLite database."""
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS todos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT,
                completed INTEGER DEFAULT 0
            )
        """)


def get_db():
    """Get a database connection."""
    return sqlite3.connect(DB_PATH)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifespan context manager for startup/shutdown."""
    init_db()
    yield


app = FastAPI(title="To-Do List API", lifespan=lifespan)


@app.get("/todos", response_model=List[Todo])
def list_todos(completed: Optional[bool] = None):
    """List all todos, optionally filtered by completion status."""
    with get_db() as conn:
        if completed is not None:
            rows = conn.execute("SELECT * FROM todos WHERE completed = ?", (int(completed),)).fetchall()
        else:
            rows = conn.execute("SELECT * FROM todos").fetchall()
    return [Todo(id=r[0], title=r[1], description=r[2], completed=bool(r[3])) for r in rows]


@app.post("/todos", response_model=Todo)
def create_todo(todo: TodoCreate):
    """Create a new todo item."""
    with get_db() as conn:
        cursor = conn.execute(
            "INSERT INTO todos (title, description, completed) VALUES (?, ?, ?)",
            (todo.title, todo.description, int(todo.completed))
        )
        conn.commit()
        todo_id = cursor.lastrowid
    return Todo(id=todo_id, title=todo.title, description=todo.description, completed=todo.completed)


@app.get("/todos/{todo_id}", response_model=Todo)
def get_todo(todo_id: int):
    """Get a specific todo by ID."""
    with get_db() as conn:
        row = conn.execute("SELECT * FROM todos WHERE id = ?", (todo_id,)).fetchone()
    if not row:
        raise HTTPException(status_code=404, detail="Todo not found")
    return Todo(id=row[0], title=row[1], description=row[2], completed=bool(row[3]))


@app.put("/todos/{todo_id}", response_model=Todo)
def update_todo(todo_id: int, todo: TodoUpdate):
    """Update an existing todo."""
    with get_db() as conn:
        existing = conn.execute("SELECT * FROM todos WHERE id = ?", (todo_id,)).fetchone()
        if not existing:
            raise HTTPException(status_code=404, detail="Todo not found")
        
        title = todo.title if todo.title is not None else existing[1]
        description = todo.description if todo.description is not None else existing[2]
        completed = todo.completed if todo.completed is not None else bool(existing[3])
        
        conn.execute(
            "UPDATE todos SET title = ?, description = ?, completed = ? WHERE id = ?",
            (title, description, int(completed), todo_id)
        )
        conn.commit()
    return Todo(id=todo_id, title=title, description=description, completed=completed)


@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int):
    """Delete a todo item."""
    with get_db() as conn:
        cursor = conn.execute("DELETE FROM todos WHERE id = ?", (todo_id,))
        conn.commit()
        if cursor.rowcount == 0:
            raise HTTPException(status_code=404, detail="Todo not found")
    return {"message": "Todo deleted"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
