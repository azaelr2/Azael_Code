# Funcionalidades del piloto

| Área | Comportamiento |
| --- | --- |
| Salud | `GET /health` responde HTTP 200 con `{"status":"ok"}`. |
| Listado | `GET /tareas` responde HTTP 200 con elementos `{id, titulo}`; al iniciar retorna `[]`. |
| Alta | `POST /tareas` acepta un título no vacío y responde HTTP 201 con ID incremental y título. |
| Validación | Título ausente, vacío o formado solo por espacios devuelve HTTP 422 mediante validación de FastAPI/Pydantic. |
| Almacenamiento | Estado en memoria del proceso; no persiste ni se replica entre procesos y se reinicia al volver a arrancar. |
| Pruebas | Tres pruebas: salud, listado vacío, y alta más listado. |
| CI | GitHub Actions instala `requirements.txt` y ejecuta `python -m pytest -q` en push y pull request. |

Fuera de alcance: persistencia, autenticación, actualización/eliminación y despliegue.
