"""Generate california_housing.csv from the sklearn dataset"""
from sklearn.datasets import fetch_california_housing
import pandas as pd

# Load the dataset from sklearn
housing = fetch_california_housing(as_frame=True)
df = housing.frame.copy()

# Save as CSV in the data folder
df.to_csv('california_housing.csv', index=False)

print(f"✅ CSV saved: data/california_housing.csv")
print(f"   Shape: {df.shape}")
print(f"   Columns: {list(df.columns)}")
print(f"\nFirst 3 rows:")
print(df.head(3).to_string())
print(f"\nTarget stats:")
print(df['MedHouseVal'].describe().round(3))