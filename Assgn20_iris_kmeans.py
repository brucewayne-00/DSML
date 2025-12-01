import seaborn as sns
from sklearn.cluster import KMeans
import pandas as pd

# Load iris dataset
df = sns.load_dataset("iris")

# Use only numeric columns for clustering
numeric_df = df.select_dtypes(include=['float64', 'int64'])

# Define KMeans model
kmeans = KMeans(n_clusters=3, init='random', n_init=1, max_iter=10, random_state=42)

# Fit model
kmeans.fit(numeric_df)

# Print final cluster centers (means)
print("\n===== Final Cluster Means =====\n")
centers = pd.DataFrame(kmeans.cluster_centers_, columns=numeric_df.columns)
print(centers)
