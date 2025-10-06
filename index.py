# 1. Imports
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import silhouette_score

# 2. Load and Merge Datasets
traffic = pd.read_csv('Metro_Interstate_Traffic_Volume.csv')
air_quality = pd.read_csv('air_quality.csv')  # hypothetical cleaned OpenAQ data

# Convert timestamps and merge on datetime
traffic['date_time'] = pd.to_datetime(traffic['date_time'])
air_quality['datetime'] = pd.to_datetime(air_quality['datetime'])

# Merge on closest timestamps (rounded to the hour)
traffic['hour'] = traffic['date_time'].dt.floor('h')
air_quality['hour'] = air_quality['datetime'].dt.floor('h')
merged = pd.merge(traffic, air_quality, left_on='hour', right_on='hour')

# 3. Feature Selection and Cleaning
features = merged[['traffic_volume', 'NO2', 'PM2.5']].dropna()

# 4. Preprocessing
scaler = StandardScaler()
scaled_features = scaler.fit_transform(features)

# 5. K-Means Clustering
kmeans = KMeans(n_clusters=3, random_state=42)
clusters = kmeans.fit_predict(scaled_features)
features['Cluster'] = clusters

# 6. Evaluation
score = silhouette_score(scaled_features, clusters)
print("Silhouette Score:", score)

# 7. Visualization
plt.figure(figsize=(8, 6))
sns.scatterplot(data=features, x='traffic_volume', y='PM2.5', hue='Cluster', palette='viridis')
plt.title('Clustering of Urban Areas by Traffic & Pollution')
plt.xlabel('Traffic Volume')
plt.ylabel('PM2.5 Levels')
plt.show()
