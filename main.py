from fastapi import FastAPI, HTTPException 
from pydantic import BaseModel 

app = FastAPI(title="Tasks CRUD API Gabriel")


class TaskCreate(BaseModel):
     title: str
     description: str = ""
     done: bool = False


class TaskUpdate(BaseModel):
     title: str | None = None
     description: str | None = None
     done: bool | None = None
          

class Task(TaskCreate):
     id: int


tasks: dict[int, Task] = {} 
next_id = 1


@app.get("/")
def health_check() :
     return {"message" : "API de tasks online Gabriel Siqueira"}


@app.get("/tasks", response_model=list[Task])
def list_tasks():
     return list(Task.values()) 

     














