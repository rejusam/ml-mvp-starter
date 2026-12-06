"""The web page people use. Streamlit Community Cloud runs this file.

Run on your laptop:  streamlit run streamlit_app.py
Nothing typed into this page is logged or stored.
"""
import json

import joblib
import pandas as pd
import streamlit as st

import config


# Load the model once and keep it in memory
@st.cache_resource
def load_model():
    return joblib.load(config.MODEL_FILE)


# Load the data once, only to set the slider ranges
@st.cache_data
def load_data():
    return pd.read_csv(config.DATA_FILE)


model = load_model()
data = load_data()

# Read the model's report card
with open(config.METRICS_FILE) as file:
    report_card = json.load(file)

# Title and one line of help
st.title("My first deployed model")
st.write("Move the sliders. The model predicts: **" + config.TARGET + "**.")

# One slider per feature, from the smallest to the largest value in the data
inputs = {}
for feature in config.FEATURES:
    smallest = float(data[feature].min())
    largest = float(data[feature].max())
    middle = float(data[feature].median())
    inputs[feature] = st.slider(feature, smallest, largest, middle)

# Turn the slider values into a one-row table, same columns as training
one_row = pd.DataFrame([inputs])

# Ask the model
prediction = model.predict(one_row)[0]
probabilities = model.predict_proba(one_row)[0]
confidence = float(probabilities.max())

# Show the answer
st.subheader("Prediction: " + str(prediction))
st.write("Confidence: " + str(round(confidence * 100)) + "%")

# Be honest when the model is unsure
if confidence < config.CONFIDENCE_WARNING:
    st.warning("The model is not sure about this one. Treat it as a guess.")

# Show the chance of every class
chances = pd.DataFrame({"class": model.classes_, "probability": probabilities})
st.bar_chart(chances, x="class", y="probability")

# Show which model version is running
st.caption(
    "Model trained on "
    + report_card["trained_on"]
    + ", test accuracy "
    + str(report_card["test_accuracy"])
)
