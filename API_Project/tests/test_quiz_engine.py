# Using the Red-Green-Refactor method to impliment Test Driven Development

import pytest
from fastapi.testclient import TestClient
from src.quiz_engine import app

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
    
def test_add_card_to_nonexistent_deck(client):
    response = client.post("/decks/9999/cards", json={
        "question": "Ghost Question?",
        "answer": "Ghost Answer"
    })
    
    assert response.status_code == 404
    assert response.json()["detail"] == "Deck not found"
    
def test_get_cards_for_nonexistent_deck(client):
    response = client.get("/decks/9999/cards")
    
    assert response.status_code == 404
    assert response.json()["detail"] == "Deck not found"
    
# # function for testing a sample deck with cards

def test_get_cards_for_deck(client, sample_deck_with_cards):
    deck_id = sample_deck_with_cards["id"]
    response = client.get(f"/decks/{deck_id}/cards")
    
    assert response.status_code == 200
    cards = response.json()
    assert isinstance(cards, list)
    assert len(cards) == 2
    assert cards[0]["question"] == "What is a fixture?"
    
#Testing for final quiz score
def test_submit_quiz(client, sample_deck_with_cards):
    deck_id = sample_deck_with_cards["id"]
    
    # Fetch the cards to get their IDs and correct answers
    cards_response = client.get(f"/decks/{deck_id}/cards")
    cards = cards_response.json()
    
    card1_id = cards[0]["id"]
    card2_id = cards[1]["id"]
    
    # Submit answers (card 1 correct, card 2 incorrect)
    response = client.post(f"/decks/{deck_id}/quiz", json={
        "answers": [
            {"card_id": card1_id, "user_answer": "A reusable test setup"},  # Correct
            {"card_id": card2_id, "user_answer": "Wrong Answer"}            # Incorrect
        ]
    })    

    assert response.status_code == 200
    data = response.json()
    assert data["total_questions"] == 2
    assert data["correct_answers"] == 1
    assert data["score_percentage"] == 50.0
    
def test_submit_quiz_empty_deck(client, empty_deck):
    deck_id = empty_deck["id"]
    
    response = client.post(f"/decks/{deck_id}/quiz", json={
        "answers": [{"card_id": 1, "user_answer": "test"}]
    })
    
    assert response.status_code == 400
    assert response.json()["detail"] == "No flashcards found in this deck to quiz on"
    
def test_submit_quiz_invalid_card_id(client, sample_deck_with_cards):
    deck_id = sample_deck_with_cards["id"]
    
    response = client.post(f"/decks/{deck_id}/quiz", json={
        "answers": [
            {"card_id": 99999, "user_answer": "Non-existent card"}
        ]
    })
    
    assert response.status_code == 200
    data = response.json()
    assert data["correct_answers"] == 0
    assert data["score_percentage"] == 0.0
    
def test_submit_quiz_nonexistent_deck(client):
    response = client.post("/decks/99999/quiz", json={
        "answers": [{"card_id": 1, "user_answer": "anything"}]
    })
    
    assert response.status_code == 404
    assert response.json()["detail"] == "Deck not found"