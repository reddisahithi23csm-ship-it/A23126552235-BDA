import pandas as pd
from sklearn.metrics import (
    adjusted_rand_score,
    normalized_mutual_info_score
)

df = pd.read_csv("results/cluster_analysis.csv")

actual = df["ClassLabel"]
predicted = df["Cluster"]

# Calculate purity
table = pd.crosstab(predicted, actual)
purity = table.max(axis=1).sum() / table.to_numpy().sum()

# Calculate evaluation metrics
ari = adjusted_rand_score(actual, predicted)
nmi = normalized_mutual_info_score(actual, predicted)

print("\nK-MEANS EVALUATION RESULTS")
print("--------------------------")
print(f"Purity: {purity:.4f}")
print(f"Adjusted Rand Index (ARI): {ari:.4f}")
print(f"Normalized Mutual Information (NMI): {nmi:.4f}")

print("\nCluster-wise majority classes:")
print(table.idxmax(axis=1))
