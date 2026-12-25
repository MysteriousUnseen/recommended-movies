import streamlit as st
import pandas as pd
st.title("Movie Recommendation")
movies = pd.DataFrame({
    "Movie": ["Inside Out", "Toy Story", "Interstellar",
              "Joker", "Finding Nemo", "The Avengers"],
    "Genre": ["Animation", "Animation", "Sci-Fi",
              "Drama", "Animation", "Action"],
    "Rating": [8.1, 8.3, 8.7, 8.3, 8.2, 8.0]
})

# Cache Data
@st.cache_data
def get_movies():
    return movies

movies = get_movies()  

if "favorites" not in st.session_state:
    st.session_state.favorites = []

tab1, tab2= st.tabs(["Movie Recommendation", "Favorite Movies"])
with tab1:

    st.header("Find Your Movie!")
    # Create a Form
    with st.form("movie_form"):
        genre = st.selectbox(
            "Choose Genre",
            ["All", "Animation", "Sci-Fi", "Drama", "Action"]
        )
        rating = st.slider("Minimum Rating", 0.0, 10.0, 7.0)
        search = st.form_submit_button("Search")
    for i in range(len(movies)):

        name = movies["Movie"][i]
        movie_genre = movies["Genre"][i]
        movie_rating = movies["Rating"][i]

        if movie_rating >= rating and (genre == "All" or movie_genre == genre):

            st.subheader(name)
            st.write("Genre:", movie_genre)
            st.write("⭐ Rating:", movie_rating)

            if st.button("❤️ Add to Favorites", key=i):
                if name not in st.session_state.favorites:
                    st.session_state.favorites.append(name)
                    st.success("Added!")
with tab2:

    st.header("❤️ My Favorite Movies")

    for name in st.session_state.favorites:
        st.write("🎬", name)

    # Download Favorites
    favorite_movies = movies[
        movies["Movie"].isin(st.session_state.favorites)
    ]

    st.download_button(
        "⬇️ Download Favorites",
        favorite_movies.to_csv(index=False),
        "favorites.csv"
    )


