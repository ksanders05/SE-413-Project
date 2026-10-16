import pytest
from fastapi.testclient import TestClient
from main import app, decks_db

@pytest.fixture
def client():
    # Clear the database before each test to ensure a clean state
    decks_db.clear()
    return TestClient(app)