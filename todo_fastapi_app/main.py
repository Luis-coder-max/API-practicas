from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Optional, Literal, List
from pathlib import Path
from datetime import datetime
import json

app = FastAPI(
    title="API de Gestión de Tareas",
    description="API REST para gestionar una lista de tareas usando FastAPI y almacenamiento local en JSON.",
    version="1.0.0"
)

DATA_FILE = Path("tasks.json")


class TaskCreate(BaseModel):
    titulo: str = Field(..., min_length=1, description="Título de la tarea")
    descripcion: Optional[str] = Field(None, description="Descripción opcional de la tarea")
    prioridad: Optional[Literal["baja", "media", "alta"]] = Field("media", description="Prioridad de la tarea")


class TaskUpdate(BaseModel):
    estado: Literal["pendiente", "completada"] = Field(..., description="Estado de la tarea")


class Task(TaskCreate):
    id: int
    estado: Literal["pendiente", "completada"] = "pendiente"
    fecha_creacion: str


def load_tasks() -> List[dict]:
    """Carga las tareas desde el archivo JSON."""
    if not DATA_FILE.exists():
        return []

    with DATA_FILE.open("r", encoding="utf-8") as file:
        try:
            return json.load(file)
        except json.JSONDecodeError:
            return []


def save_tasks(tasks: List[dict]) -> None:
    """Guarda las tareas en el archivo JSON."""
    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=4, ensure_ascii=False)


def get_next_id(tasks: List[dict]) -> int:
    """Obtiene el siguiente ID disponible."""
    if not tasks:
        return 1
    return max(task["id"] for task in tasks) + 1


@app.get("/")
def home():
    return {"message": "Bienvenido a la API de Gestión de Tareas"}


@app.post("/tasks", response_model=Task, status_code=201)
def create_task(task: TaskCreate):
    """Crea una nueva tarea."""
    tasks = load_tasks()

    new_task = {
        "id": get_next_id(tasks),
        "titulo": task.titulo,
        "descripcion": task.descripcion,
        "prioridad": task.prioridad,
        "estado": "pendiente",
        "fecha_creacion": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    tasks.append(new_task)
    save_tasks(tasks)
    return new_task


@app.get("/tasks", response_model=List[Task])
def get_tasks():
    """Obtiene todas las tareas."""
    return load_tasks()


@app.get("/tasks/{task_id}", response_model=Task)
def get_task(task_id: int):
    """Obtiene una tarea por su ID."""
    tasks = load_tasks()

    for task in tasks:
        if task["id"] == task_id:
            return task

    raise HTTPException(status_code=404, detail="Tarea no encontrada")


@app.put("/tasks/{task_id}", response_model=Task)
def update_task_status(task_id: int, task_update: TaskUpdate):
    """Actualiza el estado de una tarea."""
    tasks = load_tasks()

    for task in tasks:
        if task["id"] == task_id:
            task["estado"] = task_update.estado
            save_tasks(tasks)
            return task

    raise HTTPException(status_code=404, detail="Tarea no encontrada")


@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    """Elimina una tarea por su ID."""
    tasks = load_tasks()

    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            save_tasks(tasks)
            return {"message": "Tarea eliminada correctamente"}

    raise HTTPException(status_code=404, detail="Tarea no encontrada")
