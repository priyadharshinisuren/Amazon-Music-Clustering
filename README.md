🎯 Problem Statement
With millions of songs available on platforms like Amazon Music, manually categorizing tracks into genres is impractical. This project automatically groups similar songs based on their audio characteristics using clustering techniques, organizing songs into meaningful clusters representing different musical genres or moods—without any prior labels.

💼 Business Use Cases
Personalized Playlist Curation: Automatically group songs that sound similar to enhance playlist generation
Improved Song Discovery: Suggest similar tracks to users based on their preferred audio profile
Artist Analysis: Help artists and producers identify competitive songs in the same audio cluster
Market Segmentation: Streaming platforms can analyze user listening patterns and optimize recommendations
✨ Features
Data Exploration & Preprocessing: Comprehensive EDA, handling missing values, and feature scaling
Multiple Clustering Algorithms: K-Means and DBSCAN implementation
Optimal Cluster Selection: Elbow method and Silhouette score analysis
Dimensionality Reduction: PCA visualization for 2D cluster representation
Model Persistence: Trained models saved for production use
Interactive Web App: Streamlit-based predictor for real-time cluster prediction
Comprehensive Analysis: Cluster profiling and genre inference
🛠️ Tech Stack
Languages & Libraries:

Python 3.8+
Pandas, NumPy - Data manipulation
Scikit-learn - Machine learning algorithms
Matplotlib - Data visualization
Streamlit - Web application framework
Algorithms:

K-Means Clustering
DBSCAN (Density-Based Spatial Clustering)
Principal Component Analysis (PCA)
StandardScaler for feature normalization


The app will launch in your browser where you can:

Adjust audio feature sliders (danceability, energy, loudness, etc.)
Get real-time cluster predictions
Visualize where your input falls in the PCA space
🔬 Methodology
1. Data Exploration & Preprocessing
Loaded single_genre_artists.csv dataset
Checked for null values, duplicates, and data types
Selected 10 audio features for clustering
2. Feature Selection
Selected Features:

danceability - How suitable a track is for dancing
energy - Intensity and activity measure
loudness - Overall loudness in decibels
speechiness - Presence of spoken words
acousticness - Confidence measure of acoustic sound
instrumentalness - Predicts whether a track contains vocals
liveness - Presence of an audience
valence - Musical positiveness
tempo - Beats per minute (BPM)
duration_ms - Track length in milliseconds
3. Feature Scaling
Applied StandardScaler to normalize all features to the same scale (mean=0, std=1) for distance-based clustering.

4. Optimal Cluster Selection
Elbow Method: Plotted WCSS (Within-Cluster Sum of Squares) for k=1 to 10
Silhouette Score: Evaluated cluster quality for k=2 to 8
Optimal k=3 clusters selected
5. Clustering Algorithms
K-Means Clustering
Applied with n_clusters=3
Assigned cluster labels to all songs
Computed cluster centroids
DBSCAN Clustering
Used as an alternative approach
Parameters: eps=0.5, min_samples=5
Identified noise/outliers effectively
6. Dimensionality Reduction
Applied PCA with 2 components for visualization
Reduced 10D feature space to 2D while preserving variance
7. Model Persistence
Saved trained K-Means model: kmeans_model.pkl
Saved fitted scaler: scaler.pkl
Exported final dataset: final_clustered_songs.csv
📊 Results
Cluster Distribution (K-Means with k=3)
Cluster	Description	Key Characteristics
0: "High danceability, high energy → Party tracks",
        1: "Low energy, high acousticness → Chill acoustic",
        2: "Moderate energy, high instrumentalness → Instrumental focus"
Evaluation Metrics
Silhouette Score Analysis: Performed for k=2 to 8 to determine optimal clustering
WCSS (Inertia): Decreased with increasing k, elbow observed at k=3
Cluster Visualization: 2D PCA projection showing clear separation

Use Case: Hip-hop playlists, live concert recordings, spoken word

📚 Skills Demonstrated
Data Exploration & Cleaning
Feature Engineering & Selection
Data Normalization (StandardScaler)
K-Means Clustering
DBSCAN Clustering
Elbow Method
Silhouette Score Analysis
Principal Component Analysis (PCA)
Cluster Visualization
Model Persistence (Joblib)
Web Application Development (Streamlit)
Python (Pandas, NumPy, scikit-learn, Matplotlib)
