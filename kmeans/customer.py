import os
import streamlit as st
import pandas as pd
import joblib

st.set_page_config(page_title="best_clustering_model.pkl", page_icon="🏬", layout="wide")

import joblib
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

MODEL_PATH = BASE_DIR / "kmeans_model.pkl"

loaded = joblib.load(MODEL_PATH)
model = loaded["KMeans"]

st.title("Mall Customer Segmentation")
st.write("Predict which customer cluster a shopper belongs to")
st.info("The model assigns customers into 5 segments (Cluster 0 to Cluster 4)")

with st.form("customer_segmentation_form"):

    st.header("1. Personal & Income Information")
    col1, col2 = st.columns(2)
    with col1:
        genre = st.selectbox("Gender (Genre)", ["Male", "Female"])
        age = st.number_input("Age", min_value=18, max_value=70, value=30)
    with col2:
        annual_income = st.number_input("Annual Income (k$)", min_value=10, max_value=150, value=50)
        spending_score = st.slider("Spending Score (1-100)", 1, 100, 50)

    st.divider()
    submitted = st.form_submit_button("Predict Customer Cluster", use_container_width=True)
    if submitted:
        new_customer = pd.DataFrame([{
            "Genre": genre,
            "Age": age,
            "Annual Income (k$)": annual_income,
            "Spending Score (1-100)": spending_score
        }])

        prediction = model.predict([[(age - 38.85) / 13.934041, (annual_income - 60.56) / 26.198977, (spending_score - 50.2) / 25.758882, int(genre == "Female"), int(genre == "Male")]])[0]

        st.divider()
        st.header("Prediction")
        st.metric(label="Assigned Customer Segment", value=f"Cluster {prediction}")
        st.success("Customer successfully grouped into Cluster.")

        st.subheader("Customer details")
        st.dataframe(new_customer, use_container_width=True)
