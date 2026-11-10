import pytest
from fastapi.testclient import TestClient
# from main import app, decks_db

@pytest.fixture
def client():
    # Clear the database before each test to ensure a clean state
    decks_db.clear()
    return TestClient(app)

@pytest.fixture
def sample_deck(client):
    # Automatically creates a deck and returns its data for tests
    response = client.post("/decks", json={
        "title": "Python Testing", 
        "description": "Learn pytest basics"
    })
    return response.json()

@pytest.fixture
def sample_deck_with_cards(client, sample_deck):
    # Creates a deck and adds sample flashcards to it
    deck_id = sample_deck["id"]
    client.post(f"/decks/{deck_id}/cards", json={
        "question": "What is a fixture?",
        "answer": "A reusable test setup"
    })
    client.post(f"/decks/{deck_id}/cards", json={
        "question": "What tool runs tests?",
        "answer": "Pytest"
    })
    return sample_deck