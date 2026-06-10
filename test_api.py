import tempfile

import pytest
from fastapi.testclient import TestClient

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from main import create_app


@pytest.fixture
def client():
    with tempfile.NamedTemporaryFile(suffix=".db", delete=True) as f:
        test_app = create_app(db_path=f.name)
        with TestClient(test_app) as c:
            yield c


def test_crear_tarea_exitosa(client):
    response = client.post("/tareas/", json={"titulo": "Test tarea"})
    assert response.status_code == 201
    data = response.json()
    assert data["titulo"] == "Test tarea"
    assert data["completada"] is False


def test_crear_tarea_sin_titulo(client):
    response = client.post("/tareas/", json={})
    assert response.status_code == 422


def test_listar_tareas(client):
    client.post("/tareas/", json={"titulo": "Tarea 1"})
    client.post("/tareas/", json={"titulo": "Tarea 2"})
    response = client.get("/tareas/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2


def test_completar_tarea(client):
    create_resp = client.post("/tareas/", json={"titulo": "Para completar"})
    tarea_id = create_resp.json()["id"]
    response = client.patch(f"/tareas/{tarea_id}/completar")
    assert response.status_code == 200
    assert response.json()["completada"] is True


def test_completar_tarea_ya_completada(client):
    create_resp = client.post("/tareas/", json={"titulo": "Ya completada"})
    tarea_id = create_resp.json()["id"]
    client.patch(f"/tareas/{tarea_id}/completar")
    response = client.patch(f"/tareas/{tarea_id}/completar")
    assert response.status_code == 422


def test_completar_tarea_inexistente(client):
    response = client.patch("/tareas/9999/completar")
    assert response.status_code == 404


def test_eliminar_tarea(client):
    create_resp = client.post("/tareas/", json={"titulo": "Para eliminar"})
    tarea_id = create_resp.json()["id"]
    response = client.delete(f"/tareas/{tarea_id}")
    assert response.status_code == 204
    list_resp = client.get("/tareas/")
    assert len(list_resp.json()) == 0


def test_eliminar_tarea_inexistente(client):
    response = client.delete("/tareas/9999")
    assert response.status_code == 404


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"