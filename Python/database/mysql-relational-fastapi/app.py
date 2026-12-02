from fastapi import FastAPI,HTTPException
import mysql.connector
from pydantic import BaseModel,field_validator
from typing import Optional
from fastapi.middleware.cors import CORSMiddleware


import uvicorn

app=FastAPI()

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5500","https://127.0.0.1:8000"],
    allow_methods=["GET", "POST", "PUT", "PATCH"],
    allow_headers=["*"]
)

class Movie(BaseModel):
    name:str
    year:str


def get_connection():
    return mysql.connector.connect(host="localhost",
                             user="root",
                             password="1234567",
                             database="movie",
                             )
@app.get("/movies")
def get_movies_list():
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM imdb")
    data = cursor.fetchall()
    
    conn.close()
    return {"message":"movies in imdb","data":data}

@app.get("/movies/{year}")
def get_movies_by_year(year:str):
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM imdb where year=%s",(year,))
    data = cursor.fetchall()
    
    conn.close()
    if not data:
          raise HTTPException(
                status_code=404,
                detail={"status_code":404,"detail":"Student not found"}
            )
    return {"data":data}

@app.post("/movies")
def add_movies(data:Movie):
    conn = get_connection()
    cursor = conn.cursor()
    try:
        
        cursor.execute("INSERT INTO imdb (name,year) VALUES(%s,%s)",(data.name,data.year))
        conn.commit()
        return {"message":"movie addedd successfully"}
    except Exception as e:
        return {"Error":e}
    finally:
                conn.close()
                

@app.delete("/movies/{year}")
def delete_movies_by_year(year:str):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM imdb where year=%s",(year,))
    conn.commit()
    deleted=cursor.rowcount
    conn.close()
    if deleted == 0:
        return {"message":"No movies deleted"}
    return {"message":"movies deleted successfully"}


@app.get("/")
def index():
    return {"message":"welcome to FAST API"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)