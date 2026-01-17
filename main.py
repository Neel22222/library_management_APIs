from fastapi import FastAPI, HTTPException
from .database import get_db_connection
from datetime import date

app = FastAPI()

@app.post("/books/")
def create_book(
    title: str,
    author: str,
    genre: str,
    publisher: str,
    publication_date: date,
    format: str,
    description: str
):
    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO main.book 
        (title, author, genre, publisher, publication_date, format, description)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        RETURNING id;
    """, (title, author, genre, publisher, publication_date, format, description))

    book_id = cur.fetchone()["id"]
    conn.commit()

    cur.close()
    conn.close()

    return {"id": book_id, "message": "Book added successfully"}

@app.get("/books/")
def get_all_books():
    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("SELECT * FROM main.book;")
    books = cur.fetchall()

    cur.close()
    conn.close()

    return books

@app.get("/books/{book_id}")
def get_book(book_id: int):
    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("SELECT * FROM main.book WHERE id = %s;", (book_id,))
    book = cur.fetchone()

    cur.close()
    conn.close()

    if not book:
        raise HTTPException(status_code=404, detail="Book not found")

    return book

@app.put("/books/{book_id}")
def update_book(
    book_id: int,
    title: str = None,
    author: str = None,
    genre: str = None,
    publisher: str = None,
    publication_date: int = None,
    format: str = None,
    description: str = None
):
    conn = get_db_connection()
    cur = conn.cursor()

    if title is not None:

        cur.execute("""
            UPDATE main.book
            SET title=%s 
            WHERE id=%s;
        """, (title,book_id ))
    
    if author is not None:

        cur.execute("""
            UPDATE main.book
            SET author=%s 
            WHERE id=%s;
        """, (author,book_id ))
        
            

    conn.commit()
    cur.close()
    conn.close()

    return {"message": "Book updated successfully"}

@app.delete("/books/{book_id}")
def delete_book(book_id: int):
    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("DELETE FROM main.book WHERE id = %s;", (book_id,))
    conn.commit()

    cur.close()
    conn.close()

    return {"message": "Book deleted successfully"}



