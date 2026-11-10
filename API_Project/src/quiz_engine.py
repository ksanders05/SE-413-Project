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