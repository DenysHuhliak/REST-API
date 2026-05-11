import pytest
from fastapi.testclient import TestClient
from main import app
from models.data import db_books

client = TestClient(app)

@pytest.fixture(autouse=True)
def clear_db():
    """Очищуємо in-memory список перед кожним тестом для ізоляції"""
    db_books.clear()
    yield

def test_create_book():
    payload = {
        "title": "1984",
        "author": "George Orwell",
        "description": "Dystopian novel",
        "status": "available",
        "year": 1949
    }
    response = client.post("/books/", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == payload["title"]
    assert "id" in data

def test_get_book_by_id():
    payload = {"title": "Test Book", "author": "Test Author", "description": "D", "status": "issued", "year": 2023}
    post_res = client.post("/books/", json=payload)
    book_id = post_res.json()["id"]

    get_res = client.get(f"/books/{book_id}")
    assert get_res.status_code == 200
    assert get_res.json()["id"] == book_id

def test_get_book_not_found():
    response = client.get("/books/123e4567-e89b-12d3-a456-426614174000")
    assert response.status_code == 404

def test_get_books_filtering():
    client.post("/books/", json={"title": "Book 1", "author": "Taras Shevchenko", "description": "D1", "status": "available", "year": 1840})
    client.post("/books/", json={"title": "Book 2", "author": "Ivan Franko", "description": "D2", "status": "issued", "year": 1890})
    
    response_status = client.get("/books/?status=issued")
    assert response_status.status_code == 200
    assert len(response_status.json()) == 1
    assert response_status.json()[0]["title"] == "Book 2"

    response_author = client.get("/books/?author=shevchenko")
    assert len(response_author.json()) == 1
    assert response_author.json()[0]["author"] == "Taras Shevchenko"

def test_get_books_sorting():
    client.post("/books/", json={"title": "Zebra", "author": "A", "description": "D", "status": "available", "year": 2010})
    client.post("/books/", json={"title": "Apple", "author": "B", "description": "D", "status": "available", "year": 1990})

    response_year = client.get("/books/?sort_by=year")
    data_year = response_year.json()
    assert data_year[0]["title"] == "Apple"
    assert data_year[1]["title"] == "Zebra"

def test_delete_book_idempotent():
    payload = {"title": "To Delete", "author": "Author", "description": "Desc", "status": "available", "year": 2020}
    post_res = client.post("/books/", json=payload)
    book_id = post_res.json()["id"]

    del_res_1 = client.delete(f"/books/{book_id}")
    assert del_res_1.status_code == 204

    del_res_2 = client.delete(f"/books/{book_id}")
    assert del_res_2.status_code == 204
    
    assert client.get(f"/books/{book_id}").status_code == 404

def test_validation_error():
    payload = {
        "title": "Invalid Book",
        "author": "Author",
        "description": "Desc",
        "status": "available",
        "year": -5 
    }
    response = client.post("/books/", json=payload)
    assert response.status_code == 422 