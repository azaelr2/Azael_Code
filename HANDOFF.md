# HANDOFF — piloto FastAPI de tareas

## Alcance implementado

API mínima en `app/main.py`: `GET /health`, `GET /tareas` y `POST /tareas`. El alta valida título no vacío (incluido el caso de espacios solamente), asigna IDs incrementales y responde `201`. La validación inválida devuelve `422`. El estado vive únicamente en la memoria del proceso y no sobrevive a su reinicio.

## Verificación

Los comandos reproducibles son instalar dependencias con `python -m pip install -r requirements.txt`, iniciar con `uvicorn app.main:app --reload` y ejecutar `python -m pytest -q`. El registro `3 passed` corresponde a una ejecución local anticipada del Implementador, realizada antes de la aprobación estática; no constituye la verificación formal. Revisor aprobó localmente el commit previo `e1d66337ca57761892877dfbc36ccd586c63e99d`. Verificador todavía no ha ejecutado pytest ni smoke. El workflow `.github/workflows/tests.yml` está configurado para instalar requirements y ejecutar pytest en GitHub Actions, pero esa ejecución remota sigue pendiente.

Este repositorio no tenía una convención previa de receta/skill de verificación; se documentaron los comandos reproducibles en `README.md` en vez de agregar una estructura nueva.

## Estado de Git

Implementación basada en `main` (`d84f601619f3d184ab2ff7ef9dbacc025145f9e4`) en la rama `feature/piloto-fastapi-tareas`, con commit local. La sesión GitHub CLI se reportó sin autenticar (`You are not logged into any GitHub hosts. To log in, run: gh auth login`); no se inició sesión. El push intentado previamente terminó con código 128: `fatal: could not read Username for 'https://github.com': terminal prompts disabled`. No hubo push ni PR: GitHub Actions y el PR remoto siguen pendientes; el borrador requiere un conector autenticado.

## Límites conocidos

No hay base de datos, autenticación ni garantías para varios procesos. Al reiniciar la aplicación se vacían las tareas y el contador vuelve al inicio. El alcance se limita a los tres endpoints y tres pruebas acordados.
