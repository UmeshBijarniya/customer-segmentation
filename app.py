import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from segmentation import load_data, preprocess_data, train_kmeans, add_cluster_labels

st.title("Mall Customer Segmentation")

# Load data
df = load_data('Mall_Customers.csv')
st.write("Sample Data:", df.head())

# Preprocess and cluster
scaled_features = preprocess_data(df)
n_clusters = st.slider("Select number of clusters", 2,8, 5)
labels, kmeans = train_kmeans(scaled_features, n_clusters)
df = add_cluster_labels(df, labels)

# Show cluster counts
st.write("Cluster Counts:", df['Cluster'].value_counts())

# Visualize clusters
fig, ax = plt.subplots()
sns.scatterplot(x='Annual Income (k$)', y='Spending Score (1-100)', hue='Cluster', data=df, palette='Set2', ax=ax)
st.pyplot(fig)

# Show cluster profiles
st.write("Cluster Profiles:", df.groupby('Cluster')[['Age', 'Annual Income (k$)', 'Spending Score (1-100)']].mean())
