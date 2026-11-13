import numpy as np
import pandas as pd

# Read original dataset
columns = [
    "Flow Duration",
    "Total Fwd Packets",
    "Total Backward Packets",
    "Flow Bytes/s",
    "SYN Flag Count",
    "ClassLabel"
]

df = pd.read_csv("dataset/sample.csv", names=columns)
X = np.loadtxt("dataset/kmeans_scaled.csv", delimiter=",")

if len(df) != len(X):
    raise ValueError("Original and scaled dataset row counts do not match!")

# Exact Mahout cluster centers
centers = {
    16397: [0.8120607943792193, 0.9575662504356512, 1.0136086519803265, -0.21388842650322976, -0.07063170713301233],
    93909: [-0.484855335789933, -0.1335773367595014, -0.005974004411125308, 0.7405470565177282, -0.1592404019360577],
    87047: [0.429424975961575, -0.5214230290124003, -1.0558553659416252, -1.3492025684877464, 0.001327644236301103],
    52907: [-1.2336185582467016, -0.9289067259850067, -0.6233622593965802, 0.8467498923041318, 0.3253912829705245]
}

cluster_ids = list(centers.keys())
center_matrix = np.array(list(centers.values()))

# Calculate squared Euclidean distances
distances = np.sum(
    (X[:, np.newaxis, :] - center_matrix[np.newaxis, :, :]) ** 2,
    axis=2
)

# Assign each record to its nearest cluster
nearest = np.argmin(distances, axis=1)
df["Cluster"] = [cluster_ids[i] for i in nearest]

print("\nTOTAL RECORDS:", len(df))

print("\nCLUSTER COUNTS:")
print(df["Cluster"].value_counts().sort_index())

print("\nCLASS DISTRIBUTION:")
print(pd.crosstab(df["Cluster"], df["ClassLabel"]))

print("\nCLUSTER-WISE CLASS PERCENTAGES:")
print(
    pd.crosstab(
        df["Cluster"],
        df["ClassLabel"],
        normalize="index"
    ).mul(100).round(2)
)

# Save detailed results
df.to_csv("results/cluster_analysis.csv", index=False)

print("\nSaved detailed results to results/cluster_analysis.csv")
