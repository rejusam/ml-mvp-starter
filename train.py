"""Train the model, save it, and save its report card.

Run:   python train.py
Makes: model.joblib  (the trained pipeline)
       metrics.json  (test accuracy, date, library version)
"""
import json
from datetime import date

import joblib
import pandas as pd
import sklearn
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

import config

# Read the data
data = pd.read_csv(config.DATA_FILE)

# Drop rows that have no answer (we cannot learn from them)
data = data.dropna(subset=[config.TARGET])

# X = the inputs, y = the answer
X = data[config.FEATURES]
y = data[config.TARGET]

# Keep 25% back as a test the model never sees while learning
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.25,
    random_state=42,
    stratify=y,
)

# The pipeline: every step the data goes through, in order
model = Pipeline(
    steps=[
        ("fill_missing", SimpleImputer(strategy="median")),  # fill gaps
        ("scale", StandardScaler()),                         # same scale for every column
        ("classify", LogisticRegression(max_iter=1000)),     # the model itself
    ]
)

# Learn from the training rows
model.fit(X_train, y_train)

# Score it on the held-back test rows
test_accuracy = model.score(X_test, y_test)
print("Test accuracy:", round(test_accuracy, 3))
print("Quality target:", config.QUALITY_TARGET)

# Save the whole pipeline to one file
joblib.dump(model, config.MODEL_FILE)
print("Saved", config.MODEL_FILE)

# Save the report card next to it
report_card = {
    "test_accuracy": round(test_accuracy, 3),
    "trained_on": date.today().isoformat(),
    "training_rows": len(X_train),
    "scikit_learn_version": sklearn.__version__,
}
with open(config.METRICS_FILE, "w") as file:
    json.dump(report_card, file, indent=2)
print("Saved", config.METRICS_FILE)
