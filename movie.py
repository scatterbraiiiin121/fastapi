import sqlite3
from fastapi import FastAPI


app = FastAPI()

def get_connection():
    return sqlite3.connect("movie.db")

def create_table():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS movies(
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   title TEXT,
                   year INTEGER,
                   director TEXT)
                   """)
    conn.commit()
    conn.close()

create_table()

@app.post('/movies')
def add_movie(title: str, year: int, director: str):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        'INSERT INTO movies(title, year, director) VALUES (?,?,?)',
        (title, year, director))
    conn.commit()
    conn.close()
    return {"message": "movie added successfully"}

@app.get("/movies")
def get_movies():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM movies")
    movies = cursor.fetchall()
    conn.close()
    return movies

@app.get('/movies/{movie_id}')
def get_a_movie(movie_id: int):
    conn = get_connection()
    cursor = conn.cursor()
    movie = cursor.execute(
    "SELECT * FROM movies WHERE id=?",(movie_id,)).fetchone()
    conn.close()

    return movie

@app.put('/movies/{movie_id}')
def update(movie_id: int, new_title: str):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('UPDATE movies SET title=? WHERE id=?', (new_title, movie_id))
    conn.commit()
    conn.close()

    return {"message": "movie updated"}

@app.delete('/movies/{movie_id}')
def delete(movie_id: int):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM movies WHERE id=?', (movie_id,))
    conn.commit()
    conn.close()

    return {"message": "movie deleted"}

