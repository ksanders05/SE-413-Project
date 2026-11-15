from fastapi import FastAPI, status
from pydantic import BaseModel

app = FastAPI()

# Pydantic model for incoming request data
class DeckCreate(BaseModel):
    title: str
    description: str

# Temporary in-memory storage for our decks
decks_db = []

@app.post("/decks", status_code=status.HTTP_201_CREATED)
def create_deck(deck: DeckCreate):
    new_deck = {
        "id": len(decks_db) + 1,
        "title": deck.title,
        "description": deck.description
    }
    decks_db.append(new_deck)
    return new_deck

@app.get("/decks")
def get_decks():
    return decks_db

class FlashcardCreate(BaseModel):
    question: str
    answer: str

# Temporary storage for flashcards
flashcards_db = []

@app.post("/decks/{deck_id}/cards", status_code=status.HTTP_201_CREATED)
def add_flashcard(deck_id: int, card: FlashcardCreate):
    # Optional: Verify the deck exists first (returns 404 if not found)
    deck_exists = any(d["id"] == deck_id for d in decks_db)
    if not deck_exists:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="Deck not found")
        
    new_card = {
        "id": len(flashcards_db) + 1,
        "deck_id": deck_id,
        "question": card.question,
        "answer": card.answer
    }
    flashcards_db.append(new_card)
    return new_card

@app.get("/decks/{deck_id}/cards")
def get_cards_for_deck(deck_id: int):
    # Verify the deck exists
    deck_exists = any(d["id"] == deck_id for d in decks_db)
    if not deck_exists:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="Deck not found")
        
    # Return all cards matching this deck_id
    deck_cards = [card for card in flashcards_db if card["deck_id"] == deck_id]
    return deck_cards

from typing import List
from fastapi import HTTPException

class QuizAnswerItem(BaseModel):
    card_id: int
    user_answer: str

class QuizSubmission(BaseModel):
    answers: List[QuizAnswerItem]

@app.post("/decks/{deck_id}/quiz")
def submit_quiz(deck_id: int, submission: QuizSubmission):
    # Verify the deck exists
    deck_exists = any(d["id"] == deck_id for d in decks_db)
    if not deck_exists:
        raise HTTPException(status_code=404, detail="Deck not found")
        
    # Get all cards for this specific deck
    deck_cards = [card for card in flashcards_db if card["deck_id"] == deck_id]
    if not deck_cards:
        raise HTTPException(status_code=400, detail="No flashcards found in this deck to quiz on")
        
    # Create a lookup map of card_id -> correct answer
    card_answer_map = {card["id"]: card["answer"] for card in deck_cards}
    
    correct_count = 0
    total_questions = len(deck_cards)
    
    for item in submission.answers:
        if item.card_id in card_answer_map:
            # Case-insensitive comparison for user friendliness
            if card_answer_map[item.card_id].strip().lower() == item.user_answer.strip().lower():
                correct_count += 1
                
    score_percentage = (correct_count / total_questions) * 100 if total_questions > 0 else 0.0
    
    return {
        "total_questions": total_questions,
        "correct_answers": correct_count,
        "score_percentage": score_percentage
    }