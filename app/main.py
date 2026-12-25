from typing import List

from fastapi import FastAPI, status
from pydantic import BaseModel, Field, field_validator


class TareaEntrada(BaseModel):
    titulo: str = Field(min_length=1)

    @field_validator("titulo", mode="before")
    @classmethod
    def titulo_no_vacio(cls, value: object) -> object:
        if isinstance(value, str):
            value = value.strip()
        return value


class Tarea(BaseModel):
    id: int
    titulo: str


app = FastAPI(title="Azael_Code Tareas", version="0.1.0")
app.state.tareas = []
app.state.siguiente_id = 1


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/tareas", response_model=List[Tarea])
def listar_tareas() -> list[dict[str, object]]:
    return app.state.tareas


@app.post("/tareas", response_model=Tarea, status_code=status.HTTP_201_CREATED)
def crear_tarea(entrada: TareaEntrada) -> dict[str, object]:
    tarea = {"id": app.state.siguiente_id, "titulo": entrada.titulo}
    app.state.siguiente_id += 1
    app.state.tareas.append(tarea)
    return tarea
