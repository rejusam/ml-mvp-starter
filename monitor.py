"""Level 6 and 7: watch the model, then decide: keep shipping, or fix first.

Run:  python monitor.py

The "new" data here is pretend: real rows with body mass shifted by
SHIFT grams, as if a new scale was badly set. Change SHIFT to 0 and run
again to see a healthy result.
"""
import joblib
import pandas as pd
from scipy.stats import ks_2samp

import config

# Pretend problem: change this to 0 to see a healthy model
SHIFT = 400

# The data the model learned from
training_data = pd.read_csv(config.DATA_FILE).dropna(subset=config.FEATURES)

# Pretend "this week's" data
new_data = training_data.copy()
new_data["body_mass_g"] = new_data["body_mass_g"] + SHIFT

# Check 1: has any input column drifted away from the training data?
drifted_columns = []
for column in config.FEATURES:
    result = ks_2samp(training_data[column], new_data[column])
    if result.pvalue < config.DRIFT_ALERT:
        drifted_columns.append(column)
    print(f"{column:20s} p = {result.pvalue:.4f}")

# Check 2: how often is the model unsure on the new data?
model = joblib.load(config.MODEL_FILE)
confidence = model.predict_proba(new_data[config.FEATURES]).max(axis=1)
unsure_share = (confidence < config.CONFIDENCE_WARNING).mean()
print(f"Unsure predictions: {unsure_share:.0%}")

# The decision (Level 7)
print()
if len(drifted_columns) > 0:
    print("BUDGET SPENT: drift in", drifted_columns)
    print("Stop adding features. Check the data, retrain, then ship.")
else:
    print("BUDGET LEFT: inputs look like the training data. Keep shipping.")
