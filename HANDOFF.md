# HANDOFF — piloto FastAPI de tareas

## Alcance implementado

API mínima en `app/main.py`: `GET /health`, `GET /tareas` y `POST /tareas`. El alta valida título no vacío (incluido el caso de espacios solamente), asigna IDs incrementales y responde `201`. La validación inválida devuelve `422`. El estado vive únicamente en la memoria del proceso y no sobrevive a su reinicio.

## Verificación

Los comandos reproducibles son instalar dependencias con `python -m pip install -r requirements.txt`, iniciar con `uvicorn app.main:app --reload` y ejecutar `python -m pytest -q`. La corrida local `3 passed` fue anticipada por el Implementador y no constituye verificación formal. El Verificador aún no ha ejecutado pytest ni smoke.

Este repositorio no tenía una convención previa de receta/skill de verificación; se documentaron los comandos reproducibles en `README.md` en vez de agregar una estructura nueva.

En el SHA publicado `305e9d507330b5cbb82b8457aefd92c67a42a88a`, los dos check runs de GitHub Actions terminaron en `FAILURE` antes de iniciar los jobs por un bloqueo de facturación: [run 51755436824](https://github.com/azaelr2/Azael_Code/actions/runs/51755436824) y [run 51755430957](https://github.com/azaelr2/Azael_Code/actions/runs/51755430957). pytest no llegó a ejecutarse. Estos resultados no significan que pytest haya fallado ni que CI esté verde.

La revisión de ese SHA pidió ajustes debido al estado documentado en HANDOFF. Después de esta corrección, el Verificador debe esperar una nueva aprobación estática del SHA posterior a este cambio antes de ejecutar pytest o smoke.

Este update es solo documental. El commit nuevo cambia el SHA de la rama; no se modifican `app/`, tests ni workflow.

## Estado de Git

El PR [#1](https://github.com/azaelr2/Azael_Code/pull/1) está `OPEN` y `DRAFT`. La rama es `feature/piloto-fastapi-tareas`, con base `main` en `d84f601619f3d184ab2ff7ef9dbacc025145f9e4`. El SHA publicado que corrige este cambio documental es `305e9d507330b5cbb82b8457aefd92c67a42a88a`. Se creará un commit docs-only local en esta misma rama; no se hará push.

## Límites conocidos

No hay base de datos, autenticación ni garantías para varios procesos. Al reiniciar la aplicación se vacían las tareas y el contador vuelve al inicio. El alcance se limita a los tres endpoints y tres pruebas acordados.
