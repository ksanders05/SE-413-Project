# Flashcard & Quiz Engine API

A lightweight, RESTful Flashcard and Quiz Engine built with **FastAPI** and **Pydantic**, engineered with **Test-Driven Development (TDD)** practices and verified with **100% statement and branch test coverage** using `pytest` and `pytest-cov`.

---

## Project Structure

```text
API_Project/
├── src/
│   └── quiz_engine.py        # FastAPI application, Pydantic models, and REST endpoints
├── tests/
│   ├── conftest.py           # Pytest fixtures for test isolation and reusable sample data
│   └── test_quiz_engine.py   # Comprehensive test suite covering happy paths and edge cases
└── README.md                 # Project documentation
```

---

## Features & Endpoints

The API manages study decks, flashcards, and automated quiz grading using clean in-memory storage (`decks_db` and `flashcards_db`):

| Method | Endpoint | Description | Error Handling |
| :--- | :--- | :--- | :--- |
| `POST` | `/decks` | Create a new flashcard deck (`title`, `description`) | `422` Pydantic validation |
| `GET` | `/decks` | Retrieve a list of all existing decks | Returns `[]` if empty |
| `POST` | `/decks/{deck_id}/cards` | Add a new flashcard (`question`, `answer`) to a deck | `404` Deck not found |
| `GET` | `/decks/{deck_id}/cards` | Fetch all flashcards belonging to a specific deck | `404` Deck not found |
| `POST` | `/decks/{deck_id}/quiz` | Submit answers for a deck and calculate score percentage | `404` Deck not found, `400` Empty deck |

---

## Getting Started

### Prerequisites

* Python 3.9+
* Required packages: `fastapi`, `uvicorn`, `pytest`, `pytest-cov`, `httpx`

Install dependencies if needed:
```bash
pip install fastapi uvicorn pytest pytest-cov httpx
```

### Running the API Server

From the project root (`API_Project/`), start the Uvicorn development server:

```bash
python -m uvicorn src.quiz_engine:app --reload
```

Once running, open the interactive **Swagger UI** documentation in your browser to create decks, add cards, and take quizzes live:
* **Swagger UI:** `http://127.0.0.1:8000/docs`

---

## Running Tests & Coverage

This project maintains **100% statement and branch coverage** across `src/quiz_engine.py`. 

### Run the Test Suite with Branch Coverage
```bash
python -m pytest --cov=src --cov-branch
```

### Generate an Interactive HTML Coverage Report
```bash
python -m pytest --cov=src --cov-branch --cov-report=html
```
Open `htmlcov/index.html` in any browser to inspect line-by-line statement and branch execution.

---

## Testing Architecture Highlights

* **Strict Test Isolation (`conftest.py`):** The `client` fixture resets both `decks_db` and `flashcards_db` before every test execution, preventing cross-test state pollution.
* **Modular Fixtures:** Reusable fixtures (`sample_deck`, `sample_deck_with_cards`, and `empty_deck`) eliminate boilerplate setup across tests.
* **Complete Edge-Case Coverage:** Explicitly verifies `404` responses on missing decks, `400` errors when attempting to quiz an empty deck, and graceful `0%` scoring when invalid `card_id` values are submitted.