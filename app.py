import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

# Load trained model
model_path = Path(__file__).resolve().parent / "report" / "titanic_model.pkl"
model = joblib.load(model_path)

st.set_page_config(
    page_title="Titanic Survival Predictor",
    page_icon="🚢",
    layout="centered"
)

st.title("🚢 Titanic Survival Predictor")

st.write(
    "Predict passenger survival using our Machine Learning model."
)

st.divider()



st.subheader("Passenger Information")

col1, col2 = st.columns(2)

with col1:
    age = st.number_input("Age", 1, 100, 25)
    sex = st.selectbox("Sex", ["male", "female"])
    pclass = st.selectbox("Passenger Class", [1, 2, 3])
    sibsp = st.number_input("Siblings/Spouses", 0, 10, 0)
    parch = st.number_input("Parents/Children", 0, 10, 0)

with col2:
    fare = st.number_input("Fare", min_value=0.0, value=80.0)
    embarked = st.selectbox("Embarked", ["S", "C", "Q"])
    title = st.selectbox(
        "Title", ["Mr", "Miss", "Mrs", "Master", "Rare"]
    )
    deck = st.selectbox(
        "Deck", ["Unknown", "A", "B", "C", "D", "E", "F", "G", "T"]
    )



if st.button("Predict Survival", type="primary"):

    family_size = sibsp + parch + 1

    passenger = pd.DataFrame([{
        "Age": age,
        "SibSp": sibsp,
        "Parch": parch,
        "Fare": fare,
        "FamilySize": family_size,
        "IsAlone": int(family_size == 1),
        "Pclass": pclass,
        "Sex": sex,
        "Embarked": embarked,
        "Title": title,
        "Deck": deck
    }])

    prediction = model.predict(passenger)[0]
    probability = model.predict_proba(passenger)[0][1]

    st.divider()
    st.subheader("Prediction Result")

    st.metric(
        label="Estimated Survival Probability",
        value=f"{probability * 100:.2f}%"
    )

    st.progress(float(probability))

    if prediction == 1:
        st.success("🎉 Passenger is predicted to survive!")
    else:
        st.error("Passenger is predicted not to survive.")

    st.caption(
        "Note: This is an ML-based estimate, not a guaranteed outcome."
    )