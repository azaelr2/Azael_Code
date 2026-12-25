# Azael_Code — piloto de tareas

Piloto mínimo de una API FastAPI con almacenamiento en memoria del proceso.

## Requisitos y ejecución

Se recomienda Python 3.12 o posterior.

```bash
python -m venv .venv
source .venv/bin/activate  # En Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
uvicorn app.main:app --reload
```

La API queda disponible en `http://127.0.0.1:8000`; la documentación interactiva de OpenAPI está en `/docs`.

## Contrato

- `GET /health` → `200` y `{"status":"ok"}`.
- `GET /tareas` → `200` y una lista de `{ "id": número, "titulo": texto }`; al iniciar está vacía (`[]`).
- `POST /tareas` con `{"titulo":"texto no vacío"}` → `201` y la tarea creada con ID incremental. Se rechazan títulos vacíos o compuestos solo de espacios con `422`.
- Los datos residen únicamente en memoria: no hay base de datos ni persistencia. Se pierden al reiniciar el proceso y no se comparten entre procesos.

## Pruebas

```bash
python -m pytest -q
```

El conjunto acordado contiene exactamente tres pruebas: estado de salud, lista inicialmente vacía y creación seguida de listado. GitHub Actions instala `requirements.txt` y ejecuta pytest en pushes y pull requests.

Consulta [FEATURES.md](FEATURES.md) para el alcance y [HANDOFF.md](HANDOFF.md) para el estado de entrega.
