import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

# Dataset column names
columns = [
    "Flow Duration",
    "Total Fwd Packets",
    "Total Backward Packets",
    "Flow Bytes/s",
    "SYN Flag Count",
    "ClassLabel"
]

# Load dataset
df = pd.read_csv("dataset/sample.csv", names=columns)

print("Dataset loaded successfully!")
print("Original dataset shape:", df.shape)

# Convert infinite values into missing values
df.replace([np.inf, -np.inf], np.nan, inplace=True)

# Remove rows containing missing values
df.dropna(inplace=True)

# Separate features and target
X = df.drop("ClassLabel", axis=1)
y = df["ClassLabel"]

print("\nNumber of records after cleaning:", len(df))
print("\nClass distribution:")
print(y.value_counts())

# Split into training and testing data
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Create Random Forest model
model = RandomForestClassifier(
    n_estimators=100,
    class_weight="balanced_subsample",
    random_state=42,
    n_jobs=-1
)

# Train the model
print("\nTraining Random Forest model...")
model.fit(X_train, y_train)

# Make predictions
y_pred = model.predict(X_test)

# Evaluate model
print("\n========== RANDOM FOREST RESULTS ==========")
print("Accuracy:", round(accuracy_score(y_test, y_pred) * 100, 2), "%")

print("\nClassification Report:")
print(classification_report(y_test, y_pred, zero_division=0))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))

# Save trained model
import joblib
joblib.dump(model, "random_forest_model.pkl")

print("\nModel saved as random_forest_model.pkl")
