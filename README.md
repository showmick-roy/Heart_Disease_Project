# Heart Disease Prediction Data Cleaning Project

## Overview
This project focuses on **cleaning and preprocessing a heart disease dataset** to prepare it for further analysis or machine learning. The dataset contains patient information and diagnostic results, and the goal is to transform it into a **clean, consistent, numeric format**.

---

## Dataset
- **Original dataset:** `Heart_Disease_Prediction.csv`  
- **Cleaned dataset:** `Heart_Disease_Prediction_clean.csv`  

### Columns:
Includes patient details like:
- `age`, `sex`, `chest_pain_type`, `resting_bp`, `cholesterol`, `fasting_bs_over_120`, `resting_ecg`, `max_heart_rate`, `exercise_angina`, `st_depression`, `slope_of_st`, `num_vessels_fluoro`, `thalium`, `heart_disease`

---

## Cleaning Steps
1. **Standardized column names**  
   - Removed extra spaces, converted to lowercase, replaced spaces with underscores.

2. **Renamed unclear columns**  
   - Example: `"bp"` → `"resting_bp"`, `"ekg_results"` → `"resting_ecg"`

3. **Converted numeric columns**  
   - Converted relevant columns to numeric using `pd.to_numeric()`, invalid entries replaced with `NaN`.

4. **Cleaned target column**  
   - Removed leading/trailing spaces in `heart_disease`.  
   - Created a numeric binary target column `heart_disease_binary` (`Presence` → 1, `Absence` → 0).

5. **Removed duplicate rows**  
   - Ensured unique rows and reset row indices.

6. **Saved cleaned dataset**  
   - Saved to `Heart_Disease_Prediction_clean.csv` for further analysis.

---

## Files in Repository
- `analysis.py` → Python script for data cleaning and preprocessing  
- `Heart_Disease_Prediction_clean.csv` → Cleaned dataset  
- `README.md` → Project documentation  

---

## How to Use
1. Clone the repository:
```bash
git clone https://github.com/yourusername/Heart_Disease_Project.git
