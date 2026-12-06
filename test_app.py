"""Level 2: the automatic checks. GitHub runs these on every push.

Run:  pytest -q
Green = safe to ship. Red = do not ship, fix first.
"""
import json

import joblib
import numpy as np
import pandas as pd

import config


def test_model_file_loads():
    # The saved model must open
    model = joblib.load(config.MODEL_FILE)
    assert model is not None


def test_model_meets_quality_target():
    # The quality gate: a weaker model must never reach users
    with open(config.METRICS_FILE) as file:
        report_card = json.load(file)
    assert report_card["test_accuracy"] >= config.QUALITY_TARGET


def test_probabilities_are_real_numbers():
    # No NaN, and every row of chances adds up to 1
    model = joblib.load(config.MODEL_FILE)
    data = pd.read_csv(config.DATA_FILE)
    probabilities = model.predict_proba(data[config.FEATURES])
    assert not np.isnan(probabilities).any()
    assert np.allclose(probabilities.sum(axis=1), 1.0)


def test_page_shows_a_prediction():
    # Open the web page without a browser and read what it shows
    from streamlit.testing.v1 import AppTest
    page = AppTest.from_file("streamlit_app.py").run()
    assert not page.exception
    assert page.subheader[0].value.startswith("Prediction: ")
