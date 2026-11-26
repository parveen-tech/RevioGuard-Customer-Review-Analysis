
import streamlit as st
import joblib

# Load trained model and TF-IDF vectorizer
model = joblib.load("models/sentiment_model.pkl")
vectorizer = joblib.load("models/tfidf_vectorizer.pkl")

# Dashboard title
st.title("RevioGuard")
st.subheader("Customer Review Sentiment Analysis")

# User input
review = st.text_area("Enter your customer review:")

# Predict sentiment
if st.button("Analyze Review"):
    if review.strip():
        review_vector = vectorizer.transform([review])
        prediction = model.predict(review_vector)[0]

        st.write("Predicted Sentiment:")

        if prediction == "Positive":
            st.success("Positive Review")
        elif prediction == "Negative":
            st.error("Negative Review")
        else:
            st.info("Neutral Review")
    else:
        st.warning("Please enter a review first.")
