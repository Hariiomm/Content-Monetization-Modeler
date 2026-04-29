# 📊 Content Monetization Modeler

## 🔷 Project Overview

This project focuses on predicting YouTube ad revenue using machine learning techniques. The model analyzes various video performance metrics such as views, likes, comments, watch time, and subscribers to estimate how much revenue a video can generate.

The goal is to build a simple yet effective predictive system and make it accessible through a user-friendly web application.

---

## 🔷 Problem Statement

The objective is to predict **ad revenue (in USD)** based on video performance and contextual features like category, device type, and country.

---

## 🔷 Dataset

The dataset contains information about YouTube videos, including:

* Views
* Likes
* Comments
* Watch Time (minutes)
* Video Length
* Subscribers
* Category
* Device
* Country
* Ad Revenue (Target)

---

## 🔷 Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* Matplotlib
* Streamlit

---

## 🔷 Project Workflow

### 1. Data Preprocessing

* Handled missing values using median
* Removed duplicate records
* Encoded categorical variables using Label Encoding

### 2. Model Building

Implemented multiple regression models:

* Linear Regression
* Ridge Regression
* Decision Tree
* Random Forest
* Gradient Boosting

### 3. Model Evaluation

Models were evaluated using:

* R² Score
* RMSE
* MAE

### 4. Model Selection

Linear Regression was selected as the best model due to its:

* High accuracy (~0.95 R² score)
* Simplicity
* Interpretability

---

## 🔷 Results

| Model             | R² Score |
| ----------------- | -------- |
| Linear Regression | ~0.95    |
| Ridge Regression  | ~0.95    |
| Decision Tree     | ~0.89    |
| Random Forest     | ~0.94    |
| Gradient Boosting | ~0.95    |

---

## 🔷 Streamlit Application

A web application was built using Streamlit to allow users to:

* Input video metrics
* Predict ad revenue instantly
* View results in a simple interface

---

## 🔷 How to Run the Project

### 1. Install Dependencies

```
pip install streamlit scikit-learn pandas numpy matplotlib joblib
```

### 2. Run the App

```
streamlit run app.py
```

---

## 🔷 Project Structure

```
Content_Monetization_Modeler_Project/
│── app.py
│── main.ipynb
│── model.pkl
│── youtube_ad_revenue_dataset.csv
│── Content_Monetization_Modeler.docx
│── Content_Monetization_Modeler.pdf
│── README.md
```

---

## 🔷 Conclusion

This project demonstrates how machine learning can be used to predict YouTube ad revenue effectively. The final model provides high accuracy and is integrated into a user-friendly web application for real-world usage.

---

## 🔷 Future Improvements

* Use advanced models like XGBoost
* Add feature engineering
* Deploy the application online
* Use real-world datasets

---

## 🔷 Author

**Hariom Trivedi **

---
