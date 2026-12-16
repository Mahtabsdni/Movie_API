import streamlit as st
import MovieData as db


st.title("Movies Manager")

option = st.sidebar.selectbox(
    "Select your option:",
    (
        "Insert movie by id",
        "Insert movie by name",
        "Search movie by name",
        "Show all movies",
        "Update movie",
        "Delete movie"
    ))


# ==================================

if option == "Insert movie by id":
    movie_id = st.number_input("Enter movie id:", min_value=1, max_value=250)

    if st.button("INSERT"):
        result = db.insert_movie_by_id(movie_id)

        if result != "ERROR":
            st.success("Movie added successfully")
            
        else:
            st.error("Movie not found")


# ==================================

elif option == "Insert movie by name":
    movie_name = st.text_input("Enter movie name:")

    if st.button("INSERT"):
        result = db.insert_movie_by_name(movie_name)

        if result == "Movie not found":
            st.error("Movie not found")

        elif result == "Error":
            st.error("Error")

        elif result == "Movie already exists":
            st.warning("Movie already exists")

        else:
            st.success("Movie added successfully")


# ==================================

elif option == "Search movie by name":
    name = st.text_input("Enter movie name:")

    if st.button("SEARCH"):
        result = db.select_movie_by_name(name)

        if result:
            st.write(result)
        else:
            st.error("Movie not found")


# ==================================

elif option == "Show all movies":
    if st.button("SHOW MOVIES"):
        result = db.select_all_movies()

        if result:
            st.write(result)
        else:
            st.error("Database is empty")


# ==================================

elif option == "Update movie":
    movie_id = st.number_input("Enter movie id:", min_value=1)
    name = st.text_input("Enter new movie name:")
    year = st.text_input("Enter new year:")
    country = st.text_input("Enter new country:")
    imdb = st.text_input("Enter new IMDb rating:")

    if st.button("UPDATE"):
        db.update_record_by_id(movie_id, name, year, country, imdb)
        st.success("Movie updated successfully")


# ==================================

elif option == "Delete movie":
    movie_id = st.number_input("Enter movie id:", min_value=1)

    if st.button("DELETE"):
        db.delete_record_by_id(movie_id)
        st.success("Movie deleted successfully")

