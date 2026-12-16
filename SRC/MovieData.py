import sqlite3
import requests

DB_NAME = "MoviesData.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    conn.close()
    

def create_table():
    query = '''
        CREATE TABLE IF NOT EXISTS movies
        (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        year TEXT,
        country TEXT, 
        imdb TEXT
        )
        '''
        
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(query)
    conn.commit()
    conn.close()
                

#create_table()        
#==================================
def select_all_movies():
    query = "SELECT * FROM movies"
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    result = cursor.execute(query).fetchall()
    conn.close()
    
    return result

#==================================
def select_movie_by_name(name):
    query = "SELECT * FROM movies WHERE name = ?"
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    rows = cursor.execute(query, (name,)).fetchall()
    conn.close()
    
    return rows

#==================================
def insert_movie_by_id(movie_id):
    url = f"https://moviesapi.ir/api/v1/movies/{movie_id}"
    response = requests.get(url)
    
    if response.status_code != 200:
        return "ERROR"
    else:
        response = response.json()
        title = response["title"]
        year = response["year"]
        country = response["country"]
        imdb = response["imdb_rating"]
        
        
    query = '''
    INSERT INTO movies(id, name, year, country, imdb)
    VALUES(?, ?, ?, ?, ?)
    '''    
    
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(query, (movie_id, title, year, country, imdb))
    conn.commit()
    conn.close()
    
#==================================
def insert_movie_by_name(movie_name, page=1):
    url = f"https://moviesapi.ir/api/v1/movies"
    
    new_params = {
        'q' : movie_name, 
        "page" : page 
        }
    
    response = requests.get(url, params=new_params)
        
    if response.status_code != 200:
        return "Error"
    
    response = response.json()
    if len(response["data"]) == 0:
       return "Movie not found"
        
    else:
         response = response["data"][0]
            
         movie_id = response["id"]
         title = response["title"]
         year = response["year"]
         country = response["country"]
         imdb = response["imdb_rating"]
        
        
    query = '''
    INSERT INTO movies(id, name, year, country, imdb)
    VALUES(?, ?, ?, ?, ?)
    '''
    
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM movies WHERE id = ?", (movie_id,))
    result = cursor.fetchone()
    if result:
        conn.close()
        return "Movie already exists"
    cursor.execute(query, (movie_id, title, year, country, imdb))
    conn.commit()
    conn.close() 
    
    return "Success"
    
#insert_movie_by_name("Inception")      
#==================================
def delete_record_by_id(id):
    query = "DELETE FROM movies WHERE id = ?"
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(query, (id,))
    conn.commit()
    conn.close()

#delete_record_by_id(14)    
#==================================    

def update_record_by_id(id, name, year, country, imdb):
    query = '''
    UPDATE movies
    SET name = ?, year = ?, country = ?, imdb = ?
    WHERE id = ?
    '''
    
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(query, (name, year, country, imdb, id))
    conn.commit() 
    conn.close()
    
#update_record_by_id(14, "Inception", "2011", "USA", "8.8")    