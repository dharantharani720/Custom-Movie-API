from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict, Optional

app = FastAPI(title="Custom Movie API")

# Pydantic model for a Movie
class Movie(BaseModel):
    id: int
    title: str
    director: str
    year: int
    genre: Optional[str] = None

# In-memory database as a dictionary (id -> Movie)
movies_db: Dict[int, Movie] = {}

@app.post("/movies/", response_model=Movie)
def create_movie(movie: Movie):
    if movie.id in movies_db:
        raise HTTPException(status_code=400, detail="Movie with this ID already exists")
    movies_db[movie.id] = movie
    return movie

@app.get("/movies/", response_model=list[Movie])
def read_movies():
    return list(movies_db.values())

@app.get("/movies/{movie_id}", response_model=Movie)
def read_movie(movie_id: int):
    movie = movies_db.get(movie_id)
    if not movie:
        raise HTTPException(status_code=404, detail="Movie not found")
    return movie

@app.put("/movies/{movie_id}", response_model=Movie)
def update_movie(movie_id: int, updated_movie: Movie):
    if movie_id not in movies_db:
        raise HTTPException(status_code=404, detail="Movie not found")
    # match-case logic for updating attributes
    existing_movie = movies_db[movie_id]
    match updated_movie:
        case Movie(id=_, title=title, director=director, year=year, genre=genre):
            existing_movie.title = title
            existing_movie.director = director
            existing_movie.year = year
            existing_movie.genre = genre
            movies_db[movie_id] = existing_movie
    return existing_movie

@app.delete("/movies/{movie_id}")
def delete_movie(movie_id: int):
    if movie_id not in movies_db:
        raise HTTPException(status_code=404, detail="Movie not found")
    del movies_db[movie_id]
    return {"detail": "Movie deleted"}