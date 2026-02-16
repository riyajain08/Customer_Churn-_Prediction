# Customer Churn Prediction and Analysis

## Overview

Customer churn is a major challenge for subscription-based businesses.
This project focuses on analyzing customer behavior, identifying key churn drivers, and building machine learning models to predict whether a customer is likely to churn.

The project follows a complete data science workflow, starting from data cleaning and visualization, moving through exploratory data analysis (EDA), machine learning modeling, and finally deploying insights using Streamlit and Power BI dashboards.

## Objectives

* Understand factors influencing customer churn
* Perform data cleaning and visualization
* Conduct exploratory data analysis (EDA)
* Build and evaluate machine learning models for churn prediction
* Handle class imbalance using SMOTEENN
* Deploy results using Streamlit
* Create an interactive Power BI dashboard for business insights

##  Project Workflow

* Data Cleaning
* Data Visualization
* Exploratory Data Analysis (EDA)
* Feature Selection & Preprocessing
* Model Building
* Model Evaluation
* Deployment using Streamlit
* Business Dashboard using Power BI

## Data Cleaning & Visualization

* Handled missing values and inconsistent data
* Converted categorical variables into numerical format
* Removed unnecessary columns
* Performed initial visualizations to understand:
  * Churn distribution
  * Contract types
  * Payment methods
  * Tenure patterns

## Exploratory Data Analysis (EDA)
**Key Insights (in Percentage Terms)**
* Contract Type
   * Month-to-month customers have ~42% churn
   * One-year contracts show ~11% churn
   * Two-year contracts show only ~3% churn

* Payment Method
   * Customers using Electronic Check show ~45% churn
   * Credit card / bank transfer users show only 15–18% churn

* Tenure
   * Customers with < 1 year tenure have ~50% churn
   * Customers with > 3 years tenure have ~15% churn

* Age Group
   * Senior citizens show a higher churn rate (~41%)
   * Non-senior customers churn at ~26%

These insights highlight the importance of early engagement, stable payment methods, and long-term contracts.

## Machine Learning Models

The following models were implemented:
* Decision Tree Classifier
* Random Forest Classifier

**Techniques Applied**

* Train-test split
* Hyperparameter tuning using GridSearchCV
* Class imbalance handling using SMOTEENN
* Model evaluation using:
    * Accuracy
    * Confusion Matrix
    * Classification Report

## Model Evaluation

* Random Forest outperformed Decision Tree
* Balanced performance achieved after applying SMOTEENN
* Improved recall for churned customers

## Streamlit Application

A Streamlit web app was created to:
* Take user input
* Predict customer churn in real time
* Display churn probability

## Power BI Dashboard

An interactive Power BI dashboard was created to monitor customer churn, revenue at risk, and high-risk segments.

**Key Metrics**
 * Total Customers: 7,043
 * Churn Rate: 26.54%
 * Average Tenure: 32 months
 * ARPU: $64.76
 * Monthly Revenue at Risk: $139.13K
 * Total Revenue at Risk: $456.12K
 * High-Risk Customers: 3,875

## Dashboard Insights

* Month-to-month contracts show the highest churn
* Fiber optic users churn more than DSL users
* Electronic check payment method has the highest churn
* Customers with short tenure (0–12 months) are at highest risk
* Value-added services like online security and device protection reduce churn

## Final Conclusion

The analysis shows that customers are most likely to churn if they:
* Are on month-to-month contracts
* Use electronic check payment methods
* Have short tenure
* Do not use value-added services
* Belong to higher-risk demographic groups

Early engagement and service optimization are key to reducing churn and protecting revenue.

## Business Recommendations

* Promote long-term contracts with discounts and offers
* Encourage customers to switch from electronic checks to stable payment methods
* Improve first-year customer engagement programs
* Offer online security and device protection bundles
* Design targeted retention campaigns for high-risk customer

## Tools & Technologies Used

* Python
* Pandas, NumPy
* Matplotlib, Seaborn
* Scikit-learn
* Imbalanced-learn (SMOTEENN)
* Streamlit
* Power BI
* Jupyter Notebook
