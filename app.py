
import streamlit as st
import joblib
import sys
import os

# Add src folder to Python path
sys.path.append(os.path.join(os.path.dirname(__file__), "src"))

from preprocessing import clean_text

# Load trained model and TF-IDF vectorizer
model = joblib.load("models/best_svm_model.joblib")
tfidf = joblib.load("models/tfidf_vectorizer.pkl")

# Page configuration
st.set_page_config(
    page_title="SMS Spam Detection",
    page_icon="📩",
    layout="centered"
)

# Application title
st.title("📩 SMS Spam Detection System")

st.write(
    "Enter an SMS message below to check whether it is Spam or Ham."
)

# Message input
message = st.text_area(
    "Enter your SMS message:",
    placeholder="Type your message here...",
    height=150
)

# Prediction button
if st.button("Check Message"):

    if message.strip() == "":
        st.warning("Please enter a message first.")

    else:
        # Clean the message
        cleaned_message = clean_text(message)

        # Convert message into TF-IDF features
        message_vector = tfidf.transform([cleaned_message])

        # Predict using trained SVM model
        prediction = model.predict(message_vector)[0]

        # Display result
        if prediction == 1:
            st.error("🚨 This message is SPAM!")
        else:
            st.success("✅ This message is HAM (Not Spam).")

# Footer
st.write("---")
st.caption("SMS Spam Detection | Machine Learning Project")
