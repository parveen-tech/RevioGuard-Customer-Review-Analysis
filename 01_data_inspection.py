
import pandas as pd

# Load the dataset
df = pd.read_csv("data/yelp_sentiment_master_dataset.csv")

# Understand the dataset
print("Dataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nDataset Information:")
df.info()

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:")
print(df.duplicated().sum())

print("\nFirst 5 Records:")
print(df.head())
