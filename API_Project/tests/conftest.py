import pytest
from fastapi.testclient import TestClient
from src.quiz_engine import app, decks_db, flashcards_db

@pytest.fixture
def client():
    # Clear out databases before every test to ensure clean state
    decks_db.clear()
    flashcards_db.clear()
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

@pytest.fixture
def empty_deck(client):
    response = client.post("/decks", json={
        "title": "Empty Deck", 
        "description": "A deck with no cards yet"
    })
    return response.json()