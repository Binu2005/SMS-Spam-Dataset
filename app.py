
import streamlit as st
import joblib
from pathlib import Path
from src.preprocessing import clean_text

BASE_DIR = Path(__file__).resolve().parent

model = joblib.load(BASE_DIR / "tuned_svm_model.pkl")
vectorizer = joblib.load(BASE_DIR / "tfidf_vectorizer.pkl")

st.set_page_config(
    page_title="SMS Spam Detector",
    page_icon="📩",
    layout="centered"
)

st.title("📩 SMS Spam Detection System")
st.write("A Machine Learning application to detect spam and genuine SMS messages.")

st.info("Enter an SMS message below to check whether it is Spam or Ham.")

message = st.text_area("Enter your SMS message:", height=150)

if st.button("Check Message"):
    if message.strip():
        cleaned_message = clean_text(message)
        transformed_message = vectorizer.transform([cleaned_message])
        prediction = model.predict(transformed_message)[0]

        if str(prediction).lower() in ["1", "spam"]:
            st.error("🚨 SPAM MESSAGE DETECTED!")
        else:
            st.success("✅ HAM — This is a normal message.")
    else:
        st.warning("Please enter a message first.")

st.divider()
st.caption("Group Project | SMS Spam Detection Using Machine Learning")
