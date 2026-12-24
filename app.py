import joblib
import pandas as pd
import streamlit as st

model = joblib.load("house_model.pkl")

st.title("Home Value Estimator")
st.write("Adjust the details below to estimate a house price.")

left, right = st.columns(2)
values = {
    "MedInc": left.slider("Median income (x $10,000)", 0.5, 15.0, 4.0),
    "HouseAge": right.slider("House age (years)", 1, 52, 25),
    "AveRooms": left.slider("Average rooms", 1.0, 10.0, 5.0),
    "AveOccup": right.slider("People per house", 1.0, 6.0, 3.0),
    "Latitude": left.slider("Latitude", 32.5, 42.0, 34.0),
    "Longitude": right.slider("Longitude", -124.3, -114.3, -118.0),
}

price = model.predict(pd.DataFrame([values]))[0] * 100000
st.success(f"Estimated price: ${price:,.0f}")
