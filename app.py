
import pickle
import pandas as pd 
import streamlit as st 

movies=pickle.load(open('movie_dict.pkl',mode='rb'))
similarity=pickle.load(open('similarity.pkl',mode='rb'))
data = pd.DataFrame(movies)

def recommend(movie):
    movie_index = data[data["title"] == movie].index[0]
    distance = similarity[movie_index]
    movie_list = sorted(list(enumerate(distance)), reverse=True, key = lambda x:x[1])[1:9]

    recommend_movies = []
    for i in movie_list:
        title = data.iloc[i[0]].title
        recommend_movies.append(title)

    return recommend_movies

st.title("Movie Recommendation System")
st.markdown("find movies similar to yout favouritr movies")

selected_movie = st.selectbox("Select a movie", list(data["title"].values))
btn = st.button("Recommend")
if btn:
    names = recommend(selected_movie)

    for i in range(len(names)):
        st.markdown(names[i])


