# Using the Red-Green-Refactor method to impliment Test Driven Development

from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_create_deck():
    response = client.post("/decks", json={
        "title": "Python Basics", 
        "description": "Fundamental python concepts"
    })
    
    # Red - Testing this code knowing it will fail
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Python Basics"
    assert "id" in data