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