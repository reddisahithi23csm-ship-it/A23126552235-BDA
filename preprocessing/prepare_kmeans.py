import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler

columns = [
    "Flow Duration",
    "Total Fwd Packets",
    "Total Backward Packets",
    "Flow Bytes/s",
    "SYN Flag Count",
    "ClassLabel"
]

df = pd.read_csv("dataset/sample.csv", names=columns)

X = df[columns[:5]].replace([np.inf, -np.inf], np.nan)
X = X.fillna(0).clip(lower=0)

X_log = np.log1p(X)
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X_log)

np.savetxt(
    "dataset/kmeans_scaled.csv",
    X_scaled,
    delimiter=",",
    fmt="%.8f"
)

print("K-Means preparation completed!")
print("Records:", len(X_scaled))
print("Features:", X_scaled.shape[1])
