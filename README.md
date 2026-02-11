# 🌊 Flood Probability Prediction System

## 📌 Problem Statement

Floods cause significant environmental and infrastructural damage.  
This project predicts flood probability using environmental and infrastructure-related features to support data-driven risk assessment and early analysis.

---

## 📊 Dataset Overview

The dataset includes key flood-impact factors:

- 🌧 Monsoon Intensity  
- 🏞 Topography & Drainage  
- 🌊 River Management  
- 🏙 Urbanization  
- 🌳 Deforestation  
- 🌍 Climate Change  
- 🏗 Dams Quality  
- 🔎 Additional environmental & infrastructure indicators  

**🎯 Target Variable:**  
`FloodProbability` (continuous value between 0 and 1)

---

## 🧠 Machine Learning Approach

- 🔍 Performed Exploratory Data Analysis (Univariate, Bivariate, Multivariate)
- ⚖ Applied RobustScaler to handle outliers effectively
- 🌲 Trained a Random Forest Regressor to model non-linear feature interactions
- 📏 Evaluated performance using Root Mean Squared Error (RMSE)

---

## 📈 Model Performance

- 📊 RMSE ≈ **0.026**
- ✅ Low average prediction error indicates strong predictive capability

---

## 🚀 Deployment

The application is built using **Streamlit** and deployed as an interactive web application.

Users can input environmental and infrastructure parameters to instantly receive predicted flood probability.

---

## 🛠 Tech Stack

- 🐍 Python  
- 📊 Pandas  
- 🔢 NumPy  
- 🤖 Scikit-learn  
- 🌐 Streamlit  

---

## ▶️ How to Run Locally

```bash
git clone <your-repo-link>
cd flood
pip install -r requirements.txt
streamlit run app.py
```

---

## 📂 Project Structure

```
flood/
│
├── app.py
├── flood_rf_model.pkl
├── scaler.pkl
├── requirements.txt
└── README.md
```

---

## 🎯 Key Highlights

- ✅ End-to-end ML pipeline (EDA → Preprocessing → Modeling → Evaluation → Deployment)
- ✅ Regression-based flood risk estimation
- ✅ Live web application deployment
- ✅ Clean and production-ready project structure

---

## 🌐 Live Demo

🔗 Try the deployed application here:  
https://huggingface.co/spaces/AshwaqDS7/flood-risk-predictor

