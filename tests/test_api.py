import pytest
from fastapi.testclient import TestClient

from app.main import app


@pytest.fixture
def client():
    app.state.tareas.clear()
    app.state.siguiente_id = 1
    with TestClient(app) as test_client:
        yield test_client


def test_health_devuelve_ok(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_lista_de_tareas_inicialmente_vacia(client):
    response = client.get("/tareas")

    assert response.status_code == 200
    assert response.json() == []


def test_crear_tarea_y_listar(client):
    creada = client.post("/tareas", json={"titulo": "Preparar piloto"})

    assert creada.status_code == 201
    assert creada.json() == {"id": 1, "titulo": "Preparar piloto"}

    listado = client.get("/tareas")
    assert listado.status_code == 200
    assert listado.json() == [{"id": 1, "titulo": "Preparar piloto"}]
