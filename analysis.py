import numpy as np  
import pandas as pd

# Load dataset
df = pd.read_csv("G:\\new project\\cleaning\\archive\\Heart_Disease_Prediction.csv")
print(df.head())
print(df.info())
print(df.describe())

print("\nMissing values by column:\n", df.isnull().sum())
print("\nDuplicate rows:", df.duplicated().sum())

# Standardize column names
df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
)

# Rename unclear columns
df = df.rename(columns={
    "bp": "resting_bp",
    "fbs_over_120": "fasting_bs_over_120",
    "ekg_results": "resting_ecg",
    "max_hr": "max_heart_rate",
    "number_of_vessels_fluro": "num_vessels_fluoro",
    "thallium": "thalium"
})

# Convert data types
numeric_cols = [
    "age", "sex", "chest_pain_type", "resting_bp", "cholesterol",
    "fasting_bs_over_120", "resting_ecg", "max_heart_rate",
    "exercise_angina", "st_depression", "slope_of_st",
    "num_vessels_fluoro", "thalium"
]
for col in numeric_cols:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    else:
        print(f"Column not found: {col}")

# Clean target column & create binary target
df["heart_disease"] = df["heart_disease"].str.strip()
df["heart_disease_binary"] = df["heart_disease"].map({
    "Presence": 1,
    "Absence": 0
})

# Remove duplicates
df = df.drop_duplicates().reset_index(drop=True)

# Save cleaned file
df.to_csv("Heart_Disease_Prediction_clean.csv", index=False)
print("\nSaved: Heart_Disease_Prediction_clean.csv")
