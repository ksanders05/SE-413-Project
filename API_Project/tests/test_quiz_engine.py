# Using the Red-Green-Refactor method to impliment Test Driven Development

import pytest
from fastapi.testclient import TestClient
from main import app

def test_create_deck(client):
    response = client.post("/decks", json={
        "title": "Python Basics", 
        "description": "Fundamental python concepts"
    })
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Python Basics"

def test_get_decks(client):
    # The database is guaranteed to be empty here thanks to the conftest fixture
    client.post("/decks", json={"title": "Math 101", "description": "Algebra basics"})
    
    response = client.get("/decks")
    assert response.status_code == 200
    assert len(response.json()) == 1
    
#These first two functions have been tested