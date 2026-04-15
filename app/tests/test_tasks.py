import pytest
from fastapi.testclient import TestClient

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from main import app

client = TestClient(app)


@pytest.fixture(autouse=True)
def clear_store():
    """Reset the in-memory store before each test."""
    from routes import tasks as tasks_module
    tasks_module._store.clear()
    tasks_module._counter = 0
    yield


# --- Create ---

def test_create_task_returns_201():
    response = client.post("/tasks/", json={"title": "Write Dockerfile"})
    assert response.status_code == 201
    data = response.json()
    assert data["id"] == 1
    assert data["title"] == "Write Dockerfile"
    assert data["status"] == "pending"


def test_create_task_with_all_fields():
    response = client.post("/tasks/", json={
        "title": "Deploy to EKS",
        "description": "Use Helm chart",
        "status": "in_progress",
    })
    assert response.status_code == 201
    data = response.json()
    assert data["description"] == "Use Helm chart"
    assert data["status"] == "in_progress"


def test_create_task_empty_title_fails():
    response = client.post("/tasks/", json={"title": ""})
    assert response.status_code == 422


# --- List ---

def test_list_tasks_empty():
    response = client.get("/tasks/")
    assert response.status_code == 200
    assert response.json() == []


def test_list_tasks_returns_all():
    client.post("/tasks/", json={"title": "Task A"})
    client.post("/tasks/", json={"title": "Task B"})
    response = client.get("/tasks/")
    assert len(response.json()) == 2


# --- Get ---

def test_get_task_by_id():
    client.post("/tasks/", json={"title": "My Task"})
    response = client.get("/tasks/1")
    assert response.status_code == 200
    assert response.json()["title"] == "My Task"


def test_get_task_not_found():
    response = client.get("/tasks/999")
    assert response.status_code == 404


# --- Update ---

def test_update_task_status():
    client.post("/tasks/", json={"title": "Pending task"})
    response = client.put("/tasks/1", json={"status": "done"})
    assert response.status_code == 200
    assert response.json()["status"] == "done"


def test_update_task_not_found():
    response = client.put("/tasks/999", json={"title": "Ghost"})
    assert response.status_code == 404


# --- Delete ---

def test_delete_task():
    client.post("/tasks/", json={"title": "To be deleted"})
    response = client.delete("/tasks/1")
    assert response.status_code == 204
    assert client.get("/tasks/1").status_code == 404


def test_delete_task_not_found():
    response = client.delete("/tasks/999")
    assert response.status_code == 404
