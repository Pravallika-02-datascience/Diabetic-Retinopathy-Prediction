# 👁️ Diabetic Retinopathy Prediction

An **end-to-end Machine Learning project** to detect **Diabetic Retinopathy** using patient vitals.

## 📊 Dataset
- 6000 patients
- Features: Age, Systolic BP, Diastolic BP, Cholesterol
- Target: Retinopathy (Yes/No)

## ⚙️ Approach
1. Data Cleaning & EDA
2. Preprocessing (scaling + imputation)
3. Models: Logistic Regression, Random Forest
4. Evaluation (Accuracy, Precision, Recall, F1, ROC-AUC)
5. Deployment: Streamlit App

## 🏆 Results
- Logistic Regression: 78% accuracy, 76% recall
- Random Forest: **85% accuracy, 88% recall** (best model)

✅ Final Model: Random Forest

## 🚀 Run Locally
```bash
pip install -r requirements.txt
streamlit run app.py
