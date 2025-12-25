from fastapi import FastAPI, HTTPException
import uvicorn
from pydantic import BaseModel

app = FastAPI()


books = [
    {
        "id":1,
        "title": "Один",
        "author": "Человек"
    },
    {
        "id":2,
        "title": "Два",
        "author": "Собака"
    },
    ]


@app.get("/books", tags=["Книги"])
def read_books():
    return books

@app.get("/books/{id}", tags=["Книги"])
def get_book(id: int):
    for book in books:
        if book['id'] == id:
            return book
    raise HTTPException(status_code=404, detail="Книги нет")

class NewBook(BaseModel):
    tittle:str
    author: str


@app.post("/books")
def create_book(new_book: NewBook):
    books.append({
        "id": len(books) + 1,
        "tittle": new_book.tittle,
        "author": new_book.author
    })
    return {"success": "True"}

if __name__ == '__main__':
    uvicorn.run("main:app", reload=True)