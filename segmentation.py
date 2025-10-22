import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

def load_data(path):
    df = pd.read_csv(path)
    return df

def preprocess_data(df):
    # Use Age, Annual Income, Spending Score for clustering
    features = df[['Age', 'Annual Income (k$)', 'Spending Score (1-100)']]
    scaler = StandardScaler()
    scaled_features = scaler.fit_transform(features)
    return scaled_features

def train_kmeans(scaled_features, n_clusters=5):
    kmeans = KMeans(n_clusters=n_clusters, random_state=42)
    labels = kmeans.fit_predict(scaled_features)
    return labels, kmeans

def add_cluster_labels(df, labels):
    df['Cluster'] = labels
    return df
