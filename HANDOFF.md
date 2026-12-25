# HANDOFF — piloto FastAPI de tareas

## Alcance implementado

API mínima en `app/main.py`: `GET /health`, `GET /tareas` y `POST /tareas`. El alta valida título no vacío (incluido el caso de espacios solamente), asigna IDs incrementales y responde `201`. La validación inválida devuelve `422`. El estado vive únicamente en la memoria del proceso y no sobrevive a su reinicio.

## Verificación

Instalar dependencias con `python -m pip install -r requirements.txt`, iniciar con `uvicorn app.main:app --reload` y ejecutar `python -m pytest -q`. Verificación local completada: `3 passed`; la suite contiene exactamente las tres pruebas acordadas. El workflow `.github/workflows/tests.yml` instala requirements y ejecuta pytest en GitHub Actions.

Este repositorio no tenía una convención previa de receta/skill de verificación; se documentaron los comandos reproducibles en `README.md` en vez de agregar una estructura nueva.

## Estado de Git

Implementación basada en `main` (`d84f601619f3d184ab2ff7ef9dbacc025145f9e4`) en la rama `feature/piloto-fastapi-tareas`, con commit local. La sesión GitHub CLI no está autenticada (`You are not logged into any GitHub hosts. To log in, run: gh auth login`); no se inició sesión. El push intentado terminó con código 128: `fatal: could not read Username for 'https://github.com': terminal prompts disabled`. No hubo push ni PR; el borrador requiere un conector autenticado.

## Límites conocidos

No hay base de datos, autenticación ni garantías para varios procesos. Al reiniciar la aplicación se vacían las tareas y el contador vuelve al inicio. El alcance se limita a los tres endpoints y tres pruebas acordados.
