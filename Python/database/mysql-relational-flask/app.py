from flask import Flask,jsonify,request
from pydantic import BaseModel,field_validator
import pymysql

app = Flask(__name__)

## Global Variable
HOST="localhost",
USER="root",
PASSWORD="1234567",
DATABASE="movie",

class Movie(BaseModel):
    name:str
    year:str
    @field_validator("year")
    @classmethod
    def check_username(cls, value):
        if value.isdigit():
            raise ValueError("year cannot contain only numbers")
        return value

def get_connection():
    return pymysql.connect(host="localhost",
                             user="root",
                             password="1234567",
                             database="movie",
                             cursorclass=pymysql.cursors.DictCursor
                             )
@app.route("/movies", methods=["GET"])
def get_movies():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM imdb")
    data = cursor.fetchall()

    conn.close()
    return jsonify(data)

@app.route("/movies/<string:year>", methods=["GET"])
def get_movies_by_year(year):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM imdb where year=%s",(year,))
    data = cursor.fetchall()

    conn.close()
    if not data:
        return jsonify({"message":"No movies in our records"})
    return jsonify(data)

# ad movies
@app.route("/movies", methods=["POST"])
def add_movies():
    data = request.get_json()
    conn = get_connection()
    cursor = conn.cursor()
    try:
        
        cursor.execute("INSERT INTO imdb (name,year) VALUES(%s,%s)",(data["name"],data["year"]))
        conn.commit()
        return jsonify({"message":"movie addedd successfully"})
    except Exception as e:
        return jsonify({"Error":e})
    finally:
                conn.close()

@app.route("/movies/<string:year>", methods=["DELETE"])
def delete_movies_by_year(year):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM imdb where year=%s",(year,))
    conn.commit()
    deleted=cursor.rowcount
    conn.close()
    if deleted == 0:
        return jsonify({"message":"No movies deleted"})
    return jsonify({"message":"movies deleted successfully"})

       
@app.route("/",methods=["GET"])
def index():
    return jsonify({"message":"Welcome to onboard"})

if __name__=="__main__":
    app.run(host='', port=8000,debug=True)