# 📊 E-Commerce Traffic, Funnel & Loyalty Prediction

End-to-end analytics project analyzing customer behavior, building a conversion funnel, and developing a machine learning model to predict loyal customers. The project includes data cleaning, exploratory analysis, funnel modeling, ML prediction, and an interactive Streamlit dashboard.

---

## 🚀 Project Overview

### Business Problem
The company has good traffic and purchases, but **only 31% of customers become loyal**.  
Goal of this project:

- Understand customer behavior  
- Identify where users drop in the funnel  
- Analyze impact of membership, discounts, satisfaction  
- Predict which customers will become loyal  
- Provide business recommendations

---

## 🚀 Live Demo

Streamlit live link:[https://e-commerce-web-funnel-dwqefvcfdhfgolzeooktap.streamlit.app/](https://e-commerce-web-funnel-dwqefvcfdhfgolzeooktap.streamlit.app/)


---

## 🧪 Dataset Description

Dataset Link: "https://www.kaggle.com/datasets/uom190346a/e-commerce-customer-behavior-dataset?resource=download"

- **350 customers**
- Features:
  - Demographics: age, gender, city  
  - Behavior: items purchased, total spend, rating  
  - Business: membership type, discount, recency  
  - Satisfaction level

### Engineered Features

- `engagement = items × rating`  
- `recency_segment` (Active/Warm/Cold/Churn)  
- `is_loyal` (Gold + recent purchase)  
- `spend_category`

---

## 🧹 Data Cleaning

- Renamed columns for consistency  
- Handled 2 missing satisfaction values using mode  
- Converted categorical types  
- Created business features  
- Validated:
  - No duplicates  
  - No negative spend  
  - Ratings within 1–5

---

## 📈 Exploratory Data Analysis

### Key Findings

- 👑 **Gold members spend ~2x more than Bronze**
- ❌ Discounts linked to **lower average spend**
- ⭐ Higher satisfaction → higher revenue  
- 🏙 San Francisco top performing city
- Recency:
  - Warm: 133  
  - Cold: 121  
  - Active: 93  
  - Churn: 3

---

## 🧱 Funnel Analysis

### Stages

1. Visitor – 350  
2. Interested – 350  
3. Engaged – 350  
4. Buyer – 267  
5. Loyal – 110

### Results

- **Buyer Rate: 76.3%**  
- **Loyal Rate: 31.4%**  
- 🔻 Biggest Drop: Buyer → Loyal (157 users)

### Segment Insight

- Loyalty exists almost only in **Gold members (94% retention)**
- Silver & Bronze → near 0 loyalty

---

## 🤖 Machine Learning Model

### Objective
Predict whether a customer will become **loyal**

### Features Used
- age  
- items  
- avg_rating  
- total_spend  
- days_last_purchase  
- discount  
- engagement

### Model Performance

| Model | Accuracy |
|-----|---------|
| Logistic Regression | 97.1% |
| Random Forest | **98.5%** |

#### Feature Importance
1. Engagement – 29%  
2. Total Spend – 22%  
3. Items – 22%  
4. Rating – 15%  
5. Discount – negligible

---

## 📊 Streamlit Dashboard

Interactive app includes:

- KPI overview  
- Funnel visualization  
- Spend vs membership  
- City performance  
- Satisfaction impact  
- 🔮 Live loyalty prediction

### Run Locally

```bash
pip install streamlit plotly joblib pandas
streamlit run app.py
```
---


📌 How to Use

Clone repo

Install requirements

Run notebooks sequentially

Launch Streamlit dashboard

Explore predictions
