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

#Red - Testing this function knowing it fails
def test_add_flashcard_to_deck(client):
    # Create a deck first to get a valid deck ID
    deck_response = client.post("/decks", json={"title": "History", "description": "World history"})
    deck_id = deck_response.json()["id"]
    
    # Add a flashcard to that deck
    response = client.post(f"/decks/{deck_id}/cards", json={
        "question": "What year did WWII end?",
        "answer": "1945"
    })
    
    assert response.status_code == 201
    data = response.json()
    assert data["question"] == "What year did WWII end?"
    assert data["deck_id"] == deck_id
    assert "id" in data
    
# function for testing a sample deck with cards

def test_get_cards_for_deck(client, sample_deck_with_cards):
    deck_id = sample_deck_with_cards["id"]
    response = client.get(f"/decks/{deck_id}/cards")
    
    assert response.status_code == 200
    cards = response.json()
    assert isinstance(cards, list)
    assert len(cards) == 2
    assert cards[0]["question"] == "What is a fixture?"