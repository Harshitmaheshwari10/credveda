# CredVeda — Real-Time Credit Risk Intelligence Platform

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/XGBoost-FF6600?style=for-the-badge&logo=xgboost&logoColor=white"/>
  <img src="https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white"/>
  <img src="https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white"/>
  <img src="https://img.shields.io/badge/Scikit--Learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white"/>
</p>

<p align="center">
  An AI-driven credit risk intelligence platform that delivers real-time company health scores with explainability, anomaly detection, and an integrated AI chatbot interface.
</p>

---

## Overview

CredVeda evaluates the creditworthiness of companies in real time using an ensemble of machine learning models. It generates a unified credit health score, flags financial anomalies, and provides SHAP-based explainability so users understand exactly why a company received its score — not just what the score is.

Built end-to-end: from raw data ingestion and model training to a Flask web application with an embedded AI chatbot, CredVeda replicates production-quality credit risk intelligence workflows.

---

## Features

- **Multi-Model Ensemble** — XGBoost, LightGBM, CatBoost, Random Forest, Logistic Regression, and MLP models trained and saved independently
- **Real-Time Scoring** — company health scores generated on demand via the scoring engine
- **SHAP Explainability** — transparent score breakdowns showing which financial features drove the result
- **AI Chatbot Interface** — integrated chatbot for querying credit insights conversationally
- **Anomaly Detection** — real-time financial event alerting for unusual patterns
- **Data Pipeline** — automated ingestion pipeline from raw financial data to model-ready features
- **SQLite Database** — lightweight persistent storage for company records and score history

---

## Tech Stack

| Layer | Technology |
|:---|:---|
| Backend | Python, Flask |
| ML Models | XGBoost, LightGBM, CatBoost, Random Forest, Logistic Regression, MLP |
| Explainability | SHAP |
| Data Processing | Pandas, NumPy, Scikit-learn |
| AI Chatbot | Python (chatbot.py) |
| Database | SQLite (credit_intelligence.db) |
| Frontend | HTML, CSS, JavaScript (Jinja2 templates) |

---

## Project Structure

```
credveda/
├── app.py                  # Main Flask application
├── chatbot.py              # AI chatbot logic
├── config.py               # Configuration settings
├── data_ingestion.py       # Data ingestion pipeline
├── database.py             # Database models and connection
├── model_training.py       # Model training scripts
├── scoring.py              # Real-time scoring engine
├── templates/              # HTML frontend templates
├── static/                 # CSS, JS, assets
├── output/                 # Model outputs and reports
├── model_xgb.joblib        # Trained XGBoost model
├── model_lgbm.joblib       # Trained LightGBM model
├── model_catb.joblib       # Trained CatBoost model
├── model_rf.joblib         # Trained Random Forest model
├── model_lr.joblib         # Trained Logistic Regression model
├── model_mlp.joblib        # Trained MLP model
└── feature_cols_*.joblib   # Feature column sets per model
```

---

## ML Models & Performance

| Model | Accuracy |
|:---|:---:|
| XGBoost | **78%** |
| LightGBM | Ensemble |
| CatBoost | Ensemble |
| Random Forest | Ensemble |
| Logistic Regression | Baseline |
| MLP Neural Network | Ensemble |

The final credit score is derived from the ensemble output, with XGBoost as the primary classifier and SHAP values used to generate per-prediction explanations.

---

## How to Run Locally

**1. Clone the repository**
```bash
git clone https://github.com/Harshitmaheshwari10/credveda.git
cd credveda
```

**2. Create a virtual environment**
```bash
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux
```

**3. Install dependencies**
```bash
pip install flask pandas numpy scikit-learn xgboost lightgbm catboost shap joblib
```

**4. Run the application**
```bash
python app.py
```

**5. Open in browser**
```
http://localhost:5000
```

---

## How It Works

```
Raw Financial Data
       ↓
Data Ingestion Pipeline (data_ingestion.py)
       ↓
Feature Engineering + Scaling
       ↓
Multi-Model Inference (XGB, LGBM, CatBoost, RF, LR, MLP)
       ↓
Ensemble Scoring Engine (scoring.py)
       ↓
SHAP Explainability Layer
       ↓
Credit Health Score + Anomaly Alerts
       ↓
Flask Web App + AI Chatbot Interface
```

---

## Key Learnings

- Bridging the gap between a working ML model and a production-ready system requires as much engineering as mathematics
- SHAP explainability is critical in financial ML — a score without a reason is not useful
- Ensemble models outperform single models significantly on imbalanced financial datasets
- End-to-end pipeline design (ingestion → training → inference → UI) is very different from notebook-based ML

---

## Author

**Harshit Maheshwari**
- GitHub: [@Harshitmaheshwari10](https://github.com/Harshitmaheshwari10)
- LinkedIn: [Harshit Maheshwari](https://www.linkedin.com/in/harshit-maheshwari-920b78361)
- Email: harshitmaheshwari321@gmail.com

---

<p align="center">Built with curiosity and a lot of debugging 🛠️</p>
