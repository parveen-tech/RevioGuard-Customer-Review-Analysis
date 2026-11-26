import pandas as pd
import joblib
import os
# Load trained model and vectorizer
model = joblib.load("models/sentiment_model.pkl")
tfidf = joblib.load("models/tfidf_vectorizer.pkl")

# Load cleaned dataset
df = pd.read_csv("data/yelp_sentiment_master_dataset.csv")

# Display dataset columns
print(df.columns.tolist())

# Generate sentiment predictions
df["predicted_sentiment"] = model.predict(
    tfidf.transform(df["text"].fillna("").astype(str))
)

# Save predictions for Power BI
df.to_csv("data/reviews_with_predictions.csv", index=False)

print("Predictions generated successfully!")
print(df[["text", "predicted_sentiment"]].head())

