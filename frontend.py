import streamlit as st
import pickle
import pandas as pd

# 1. Saved model aur data load karein
movies = pickle.load(open('movies.pkl', 'rb'))
similarity = pickle.load(open('similarity.pkl', 'rb'))

# Index reset karna zaroori hai taaki iloc aur index match karein
movies = movies.reset_index(drop=True)

# 2. Recommendation Function
def recommend(movie_title, k=5):
    movie_index = movies[movies['title'] == movie_title].index[0]
    distances = similarity[movie_index]
    movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:k+1]
    
    recommended_movies = []
    for i in movies_list:
        recommended_movies.append(movies.iloc[i[0]].title)
    return recommended_movies

# 3. Streamlit UI Design
st.set_page_config(page_title="Movie Recommender", page_icon="🎬")
st.title("🎬 AI Movie Recommendation System")
st.write("Select your favorite movie and get suggestions for similar movies:")

# Dropdown menu (Selectbox)
selected_movie = st.selectbox(
    "Select or type a movie name:",
    movies['title'].values
)

# Number of recommendations slider
num_recommendations = st.slider("How many movie recommendations would you like?", min_value=3, max_value=10, value=5)

# Recommend Button
if st.button("Recommend Movies 🚀"):
    with st.spinner("Finding the best movies..."):
        recommendations = recommend(selected_movie, k=num_recommendations)
        
        st.subheader(f"'{selected_movie}' likes  {num_recommendations} movies:")
        for idx, title in enumerate(recommendations, 1):
            st.success(f"{idx}. {title}")