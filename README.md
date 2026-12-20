
## Movie Manager

A movie management application built with Python and Streamlit. The application uses the Movies API to retrieve movie information and stores movie records in an SQLite database.

### About

Movie Manager is a simple application that allows users to manage movie information through an interactive web interface.

It connects to an external API to retrieve movie details and uses SQLite to store and manage movie records.

### Features

* Insert movies by ID.
* Insert movies by name.
* Search for movies by name.
* Display all stored movies.
* Update movie information.
* Delete movies from the database.
* Retrieve movie information from an external API.
* Store movie data in an SQLite database.

### Technologies Used

* Python
* Streamlit
* SQLite
* Requests
* Movies API

### Database Structure

The application uses a movies table with the following fields:

* ID
* Name
* Year
* Country
* IMDb Rating

### Installation

Install the required libraries:
```bash
pip install streamlit requests
```
### How to Run

Run the application using Streamlit:
```bash
streamlit run app_movie.py
```
The application uses MoviesData.db to store movie information.

### Project Structure
```plaint text
Movie_API/
│
├── SRC/
│   ├── app_movie.py
│   └── MovieData.py
│
├── MoviesData.db
├── requirements.txt
└── .gitignore
```
