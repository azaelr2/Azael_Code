# HANDOFF — piloto FastAPI de tareas

## Alcance implementado

API mínima en `app/main.py`: `GET /health`, `GET /tareas` y `POST /tareas`. El alta valida título no vacío (incluido el caso de espacios solamente), asigna IDs incrementales y responde `201`. La validación inválida devuelve `422`. El estado vive únicamente en la memoria del proceso y no sobrevive a su reinicio.

## Verificación

Los comandos reproducibles son instalar dependencias con `python -m pip install -r requirements.txt`, iniciar con `uvicorn app.main:app --reload` y ejecutar `python -m pytest -q`. La corrida local `3 passed` fue una ejecución anticipada del Implementador y no constituye verificación formal. El Verificador no ha ejecutado pytest ni smoke.

Este repositorio no tenía una convención previa de receta/skill de verificación; se documentaron los comandos reproducibles en `README.md` en vez de agregar una estructura nueva.

Para el SHA publicado de referencia `c6c4dd766a08c4647b285abd96ed8f9b92eea820` —observado antes de esta corrección documental—, los runs de pytest de GitHub Actions [51755781362](https://github.com/azaelr2/Azael_Code/actions/runs/51755781362) y [51755776136](https://github.com/azaelr2/Azael_Code/actions/runs/51755776136) terminaron en `FAILURE` antes de iniciar los jobs debido al bloqueo de facturación. pytest no llegó a ejecutarse; esto no es un fallo de la suite ni significa que CI esté verde.

Cada SHA publicado requiere su propia revisión estática antes de habilitar al Verificador. El SHA de referencia anterior no es el HEAD resultante de esta corrección documental.

La corrección es docs-only y se hace en la misma rama. No se modifican `app/`, tests ni workflow; no se ejecutan pruebas ni smoke y no se hace push.

## Estado de GitHub

El PR [#1](https://github.com/azaelr2/Azael_Code/pull/1) está `OPEN/DRAFT`. La rama es `feature/piloto-fastapi-tareas` y la base es `d84f601619f3d184ab2ff7ef9dbacc025145f9e4`. El SHA publicado `c6c4dd766a08c4647b285abd96ed8f9b92eea820` es únicamente el SHA de referencia observado antes de esta corrección documental, no el HEAD resultante. Se crea un commit docs-only local en esta misma rama; no se hace push.

## Límites conocidos

No hay base de datos, autenticación ni garantías para varios procesos. Al reiniciar la aplicación se vacían las tareas y el contador vuelve al inicio. El alcance se limita a los tres endpoints y tres pruebas acordados.
