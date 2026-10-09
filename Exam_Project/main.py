# main.py
from typing import List, Optional

from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session

import crud
import models
import schemas
from database import engine, get_db

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Library Inventory API")


#categories
@app.post(
    "/categories/",
    response_model=schemas.CategoryOut,
    status_code=status.HTTP_201_CREATED,
)
def create_category(category: schemas.CategoryCreate, db: Session = Depends(get_db)):
    if crud.get_category_by_name(db, category.name):
        raise HTTPException(status_code=400, detail="Category name already exists")
    return crud.create_category(db, category)


@app.get("/categories/", response_model=List[schemas.CategoryOut])
def list_categories(db: Session = Depends(get_db)):
    return crud.get_categories(db)


#books
@app.post(
    "/books/",
    response_model=schemas.BookOut,
    status_code=status.HTTP_201_CREATED,
)
def create_book(book: schemas.BookCreate, db: Session = Depends(get_db)):
    if not crud.get_category(db, book.category_id):
        raise HTTPException(status_code=400, detail="Category does not exist")
    if crud.get_book_by_isbn(db, book.isbn):
        raise HTTPException(status_code=400, detail="ISBN already exists")
    return crud.create_book(db, book)


@app.get("/books/", response_model=List[schemas.BookOut])
def list_books(category_id: Optional[int] = None, db: Session = Depends(get_db)):
    if category_id is not None and not crud.get_category(db, category_id):
        raise HTTPException(status_code=404, detail="Category not found")
    return crud.get_books(db, category_id)


@app.get("/books/{book_id}", response_model=schemas.BookOut)
def get_book(book_id: int, db: Session = Depends(get_db)):
    book = crud.get_book(db, book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book


@app.put("/books/{book_id}", response_model=schemas.BookOut)
def update_book(
    book_id: int, updates: schemas.BookUpdate, db: Session = Depends(get_db)
):
    book = crud.get_book(db, book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")

    data = updates.model_dump(exclude_unset=True)

    if "category_id" in data and not crud.get_category(db, data["category_id"]):
        raise HTTPException(status_code=400, detail="Category does not exist")

    if "isbn" in data and data["isbn"] != book.isbn:
        if crud.get_book_by_isbn(db, data["isbn"]):
            raise HTTPException(status_code=400, detail="ISBN already exists")

    return crud.update_book(db, book, updates)


@app.delete("/books/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_book(book_id: int, db: Session = Depends(get_db)):
    book = crud.get_book(db, book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    crud.delete_book(db, book)
