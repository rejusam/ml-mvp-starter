"""All the settings for this project, in one file.

Level 4 idea: your setup lives in a file, not in your head.
To use your own data, change this file only.
"""

# The data file (must be in this folder, numbers only in FEATURES)
DATA_FILE = "penguins_size.csv"

# The columns the model reads (numeric columns only)
FEATURES = [
    "culmen_length_mm",
    "culmen_depth_mm",
    "flipper_length_mm",
    "body_mass_g",
]

# The column the model predicts
TARGET = "species"

# Where the trained model and its report card are saved
MODEL_FILE = "model.joblib"
METRICS_FILE = "metrics.json"

# Level 7: the quality budget.
# A new model must score at least this on the test set, or it is not shipped.
QUALITY_TARGET = 0.90

# Below this confidence the app tells the user "not sure"
CONFIDENCE_WARNING = 0.60

# Level 6: below this p-value, monitor.py calls a column "drifted"
DRIFT_ALERT = 0.01
    "culmen_length_mm",
    "culmen_depth_mm",
    "flipper_length_mm",
