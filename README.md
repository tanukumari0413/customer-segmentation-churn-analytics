# 🏦 Customer Segmentation & Churn Pattern Analytics in European Banking

## Project Overview

Customer churn is one of the biggest challenges faced by retail banks. This project analyzes customer churn patterns using customer segmentation techniques to identify high-risk customer groups and support data-driven retention strategies.

The analysis is based on demographic, financial, and behavioral characteristics of customers from European banks.

---

## Project Objectives

- Measure overall customer churn rate
- Analyze churn across different customer segments
- Compare churn across European countries
- Identify high-value customers at risk
- Study the impact of age, tenure, credit score, and customer activity on churn
- Build an interactive Streamlit dashboard

---

## Dataset Features

- Credit Score
- Geography
- Gender
- Age
- Tenure
- Balance
- Number of Products
- Credit Card Ownership
- Active Member Status
- Estimated Salary
- Churn Status (Exited)

Derived Features:

- Age Group
- Credit Score Band
- Tenure Group
- Balance Segment

---

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Streamlit

---

## Dashboard Features

- Customer Filters
- KPI Dashboard
- Geography-wise Churn Analysis
- Age Group Analysis
- Tenure Analysis
- Credit Score Analysis
- Balance Segment Analysis
- Gender-wise Analysis
- Active vs Inactive Customer Analysis
- High-Value Customer Analysis
- Salary vs Balance Analysis
- Churn Distribution
- Geography × Age Group Analysis
- Top High Balance Customers
- Download Filtered Dataset

---


## Key Insights

- Churn differs across European countries.
- Middle-aged customers exhibit higher churn.
- Inactive customers are more likely to exit.
- High-value customers require focused retention strategies.
- Credit score significantly influences churn behavior.
- Balance is a stronger indicator of customer value than salary.

---

## Business Recommendations

- Develop targeted retention campaigns.
- Improve engagement for inactive customers.
- Provide loyalty rewards for premium customers.
- Focus on high-risk geographical regions.
- Monitor high-value customers regularly.

---



## How to Run

### 1. Clone the repository

```bash
git clone https://github.com/tanukumari0413/customer-segmentation-churn-analytics.git
```

### 2. Navigate to the project folder

```bash
cd customer-segmentation-churn-analytics
```
### 3. Install the required libraries

```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit application

```bash
streamlit run app.py
```