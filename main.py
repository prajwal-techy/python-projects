"""from fastapi import FastAPI
from pydantic import BaseModel



app= FastAPI()

books= [
        { 
         "id":0,
         "name":"atomic habits",
         "author":"john"
        },

        {
           "id": 1
           "name":"shades of mine"
           "author":"prajwal"
        },

        {
           "id":2
           "name":"happy days"
           "author":"sarvajith"   
        }

]
         
      
class book(BaseModel):
           id:int
           name:str
           author: str


@app.get("/")
def hello_world():
    return {"message":"hello world"}

@app.get("/books")
def get_all_books():
    return books

@app.post("/books/create")
def create_new_book(new_books):
    books.append(new_books)
    return {
        "message":"new book created"
    }

@app.delete("/books/delete/{id}")
def delete_book(id):
      for i in range (len(books)):
            books=books[i]
            if book["id"] == id:
                  books.pop(i)
                  return ("succesfull")
      return("unsuccesfull")      """

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

# Initialize FastAPI app
app = FastAPI(title="Book API", version="1.0.0")

# Pydantic Model
class Book(BaseModel):
    id: int
    name: str
    author: str

# Sample data (corrected JSON structure)
books = [
    {
        "id": 0,
        "name": "atomic habits",
        "author": "john"
    },
    {
        "id": 1,
        "name": "shades of mine", 
        "author": "prajwal"
    },
    {
        "id": 2,
        "name": "happy days",
        "author": "sarvajith"
    }
]

# Root endpoint
@app.get("/")
def hello_world():
    return {"message": "hello world"}

# Get all books
@app.get("/books")
def get_all_books():
    return books

# Create new book
@app.post("/books/create")
def create_new_book(new_book: Book):
    books.append(new_book.dict())
    return {"message": "new book created"}

# Delete book by ID
@app.delete("/books/delete/{book_id}")
def delete_book(book_id: int):
    for i in range(len(books)):
        if books[i]['id'] == book_id:
            books.pop(i)
            return {"message": "successful"}
    raise HTTPException(status_code=404, detail="Book not found")

# Update book endpoint (additional useful endpoint)
@app.put("/books/update/{book_id}")
def update_book(book_id: int, updated_book: Book):
    for i in range(len(books)):
        if books[i]['id'] == book_id:
            books[i] = updated_book.dict()
            return {"message": "book updated successfully"}
    raise HTTPException(status_code=404, detail="Book not found")

# Get book by ID
@app.get("/books/{book_id}")
def get_book_by_id(book_id: int):
    for book in books:
        if book['id'] == book_id:
            return book
    raise HTTPException(status_code=404, detail="Book not found")