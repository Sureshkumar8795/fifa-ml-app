import streamlit as st
import joblib
import pandas as pd

# Load model and columns
model = joblib.load("fifa_model.pkl")
cols = joblib.load("columns.pkl")

st.title("FIFA Match Predictor")

# Inputs
fifa_rank = st.number_input("FIFA Rank")
goals_scored = st.number_input("Goals Scored Avg")
win_rate = st.number_input("Win Rate")

# Create full input with all columns
input_data = pd.DataFrame(columns=cols)
input_data.loc[0] = 0

# Update required fields
input_data['fifa_rank'] = fifa_rank
input_data['goals_scored_avg'] = goals_scored
input_data['win_rate_last_year'] = win_rate

# Prediction
if st.button("Predict"):
    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.success("Win ✅")
    else:
        st.error("Loss ❌")