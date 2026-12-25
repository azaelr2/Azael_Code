# HANDOFF — piloto FastAPI de tareas

## Alcance implementado

API mínima en `app/main.py`: `GET /health`, `GET /tareas` y `POST /tareas`. El alta valida título no vacío (incluido el caso de espacios solamente), asigna IDs incrementales y responde `201`. La validación inválida devuelve `422`. El estado vive únicamente en la memoria del proceso y no sobrevive a su reinicio.

## Verificación

Los comandos reproducibles son instalar dependencias con `python -m pip install -r requirements.txt`, iniciar con `uvicorn app.main:app --reload` y ejecutar `python -m pytest -q`. La ejecución local `3 passed` fue anticipada por el Implementador y no constituye verificación formal. El Verificador formal todavía no ha ejecutado pytest ni smoke. En el HEAD anterior a esta corrección (`967a76fa30b6f73a0b626f94fd5c21e15a8726f4`), dos checks `pytest` de GitHub Actions terminaron en `FAILURE`: [run 51755121042](https://github.com/azaelr2/Azael_Code/actions/runs/51755121042) y [run 51755111890](https://github.com/azaelr2/Azael_Code/actions/runs/51755111890). Los logs de fallo no están disponibles: `gh run view --log-failed` reportó `log not found`.

Este repositorio no tenía una convención previa de receta/skill de verificación; se documentaron los comandos reproducibles en `README.md` en vez de agregar una estructura nueva.

## Estado de Git

El PR [#1](https://github.com/azaelr2/Azael_Code/pull/1) está `OPEN` y en estado `DRAFT`. La rama es `feature/piloto-fastapi-tareas`, con base `d84f601619f3d184ab2ff7ef9dbacc025145f9e4`. El HEAD remoto publicado antes de esta corrección documental era `967a76fa30b6f73a0b626f94fd5c21e15a8726f4`. El Revisor pidió corregir el estado remoto; esta corrección es solo documentación. No se ha realizado push de este commit de documentación; queda pendiente para el Orquestador.

## Límites conocidos

No hay base de datos, autenticación ni garantías para varios procesos. Al reiniciar la aplicación se vacían las tareas y el contador vuelve al inicio. El alcance se limita a los tres endpoints y tres pruebas acordados.
