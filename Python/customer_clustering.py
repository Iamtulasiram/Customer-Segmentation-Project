import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

# Load customer data
df = pd.read_csv("../Data/customer_data.csv")

# Select data for clustering
X = df[["Annual Income (k$)", "Spending Score (1-100)"]]

# Standardize the data
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Create K-Means model
kmeans = KMeans(n_clusters=5, random_state=42, n_init=10)

# Create customer clusters
df["Cluster"] = kmeans.fit_predict(X_scaled) + 1

# Save the clustered data
df.to_csv("../Data/customer_data_clustered.csv", index=False)

print("Customer clustering completed successfully!")
print(df.head())