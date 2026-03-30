import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt 
import pickle
import numpy as np
from streamlit_option_menu import option_menu
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load model
with open("kmean_model.pkl", "rb") as f:
                model = pickle.load(f)
st.markdown(
    "<h2 style='text-decoration: underline;'>Amazon Music Clustering</h2>", unsafe_allow_html=True)
with st.sidebar:
    selected = option_menu("Main Menu", ["Predictions", "Recommendations"], 
        icons=[ 'gear', 'star'], menu_icon="cast", default_index=1)

if selected == "Predictions":
    st.title("Predictions")

    # Input fields
    col1, col2 = st.columns(2)
    with col1:
        danceability = st.number_input('danceability:', value=0.0)
        energy = st.number_input('energy:', value=0.0)
        loudness = st.number_input('loudness:', value=0.0)
        speechiness = st.number_input('speechiness:', value=0.0)
        acousticness = st.number_input('acousticness:', value=0.0)

    with col2:
        instrumentalness = st.number_input('instrumentalness:', value=0.0)
        liveness = st.number_input('liveness:', value=0.0)
        valence = st.number_input('valence:', value=0.0)
        tempo = st.number_input('tempo:', value=0.0)
        duration_ms = st.number_input('duration_ms:', value=0.0)

    # Collect features into NumPy array
    input_data = np.array([
        danceability, energy, loudness, speechiness, acousticness,
        instrumentalness, liveness, valence, tempo, duration_ms
    ]).reshape(1, -1)

    cluster_desc = {
        0: "High danceability, high energy → Party tracks",
        1: "Low energy, high acousticness → Chill acoustic",
        2: "Moderate energy, high instrumentalness → Instrumental focus"
    }

    # Predict button
    if st.button("PREDICT"):
        prediction = model.predict(input_data)  
        cluster_label = int(prediction[0])            
        description = cluster_desc.get(cluster_label, "Unknown cluster")
        st.success(f"Cluster {cluster_label}: {description}")
else:
       st.title("Music Recommendations")

       df=pd.read_csv("C:/Users/priya/OneDrive/Desktop/datascience/music/single_genre_artists.csv")
      

# Combine text fields
       df['Combined_Text'] = df['name_song'] + ' ' + df['genres'] + ' ' + df['name_artists']

# Build TF-IDF matrix
       TFIDF_vec = TfidfVectorizer()
       TFIDF_matrix = TFIDF_vec.fit_transform(df['Combined_Text'])

# Search function
       def search(query, k=5):
         query_vec = TFIDF_vec.transform([query])
         similarity = cosine_similarity(query_vec, TFIDF_matrix).flatten()
         top_indices = similarity.argsort()[-k:][::-1]
         result = df.iloc[top_indices]
         return result
       user_query = st.text_input("Enter a keyword or phrase (e.g., 'vintage chanson')")
       if user_query:
                results = search(user_query, k=5)
                st.write("Top Recommendations:")
                st.dataframe(results[['name_song','name_artists','genres']])
