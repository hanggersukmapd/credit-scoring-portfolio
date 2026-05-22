# 🛡️ AI-Driven Credit Risk Engine

![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.20+-red.svg)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-XGBoost%20%7C%20Random%20Forest-green.svg)
![Status](https://img.shields.io/badge/Status-Production%20Ready-brightgreen.svg)

## 📌 Project Overview
This project is an end-to-end **Machine Learning Web Application** designed to predict credit risk and assess loan eligibility for Peer-to-Peer (P2P) Lending platforms. By leveraging historical financial data and advanced ensemble learning algorithms, this engine automates the credit scoring process, minimizing Non-Performing Loans (NPL) while maximizing decision efficiency.

**Live Demo:** [[Click Here](https://credit-scoring-portfolio-cajlusvg7ksejfqmczgov5.streamlit.app/#ai-driven-credit-risk-dashboard)]

## ⚙️ Key Features
* **Interactive Dashboard:** A user-friendly sidebar interface for credit analysts to input applicant financial metrics (Requested Amount, Income, Expense, Default History).
* **Real-time Inference:** Instantly calculates net savings and runs the data through a pre-trained predictive model.
* **Algorithmic Decision Making:** Outputs an immediate **APPROVED** (low risk) or **REJECTED** (high risk) status based on mathematical probability, eliminating human bias.

## 🛠️ Tech Stack & Pipeline
The project pipeline encompasses data engineering, model benchmarking, and cloud deployment:
1. **Data Engineering:** SQL & `pandas` for data aggregation, handling missing values, and feature engineering (calculating net savings).
2. **Model Benchmarking:** Comparative analysis between **Random Forest** and **XGBoost**. XGBoost was selected for production due to its superior generalization capabilities on financial tabular data, avoiding the overfitting trap often seen in basic Random Forest implementations.
3. **Model Serialization:** `joblib` for exporting the trained XGBoost model (`.pkl`).
4. **Frontend & Deployment:** Built with `streamlit` and deployed seamlessly via Streamlit Community Cloud.

## 📂 Repository Structure
```text
├── app.py                            # Main Streamlit application script
├── model_kredit_xgb_pintar.pkl       # Serialized XGBoost predictive model
├── requirements.txt                  # Python dependencies for deployment
└── README.md                         # Project documentation
