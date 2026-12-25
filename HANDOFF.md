# HANDOFF — piloto FastAPI de tareas

## Alcance implementado

API mínima en `app/main.py`: `GET /health`, `GET /tareas` y `POST /tareas`. El alta valida título no vacío (incluido el caso de espacios solamente), asigna IDs incrementales y responde `201`. La validación inválida devuelve `422`. El estado vive únicamente en la memoria del proceso y no sobrevive a su reinicio.

## Verificación

Los comandos reproducibles son instalar dependencias con `python -m pip install -r requirements.txt`, iniciar con `uvicorn app.main:app --reload` y ejecutar `python -m pytest -q`. La corrida local `3 passed` fue una ejecución anticipada del Implementador y no constituye verificación formal. El Verificador no ha ejecutado pytest ni smoke.

Este repositorio no tenía una convención previa de receta/skill de verificación; se documentaron los comandos reproducibles en `README.md` en vez de agregar una estructura nueva.

Para el SHA de referencia `310db7660bbec7e93081867fa90db28c1fbac2a3`, los runs de pytest de GitHub Actions [51756324839](https://github.com/azaelr2/Azael_Code/actions/runs/51756324839) y [51756320379](https://github.com/azaelr2/Azael_Code/actions/runs/51756320379) terminaron en `FAILURE` porque la cuenta quedó bloqueada por facturación antes de empezar los jobs. pytest no llegó a ejecutarse; esto no es un fallo de la suite y tampoco significa que CI esté verde.

Cada SHA nuevo requiere revisión estática antes de la verificación.

La corrección actual es docs-only y se realiza en la misma rama. No se modifican `app/`, tests ni workflow. No se ejecutan pruebas ni smoke.

## Estado de GitHub

El PR [#1](https://github.com/azaelr2/Azael_Code/pull/1) está `OPEN/DRAFT`. La rama es `feature/piloto-fastapi-tareas` y la base es `d84f601619f3d184ab2ff7ef9dbacc025145f9e4`. El HEAD publicado que se observó antes de esta corrección documental fue 310db7660bbec7e93081867fa90db28c1fbac2a3; esta actualización docs-only se realiza en la misma rama y su nuevo SHA se reporta por Orquestador.

## Límites conocidos

No hay base de datos, autenticación ni garantías para varios procesos. Al reiniciar la aplicación se vacían las tareas y el contador vuelve al inicio. El alcance se limita a los tres endpoints y tres pruebas acordados.
