from typing import List, Dict, Optional
from models.data import db_books

class BookRepository:
    async def get_all(self) -> List[Dict]:
        return db_books

    async def get_by_id(self, book_id: str) -> Optional[Dict]:
        for book in db_books:
            if str(book["id"]) == str(book_id):
                return book
        return None

    async def create(self, book_data: Dict) -> Dict:
        db_books.append(book_data)
        return book_data

    async def delete(self, book_id: str) -> None:
        global db_books
        db_books = [book for book in db_books if str(book["id"]) != str(book_id)]