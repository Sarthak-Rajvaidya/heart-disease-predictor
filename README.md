# ❤️ Heart Disease Prediction Using Machine Learning

## 🔗 Live Demo

**Streamlit Application:**
https://heart-disease-predictor-rwfdvdprbhyfakzd5qh5og.streamlit.app/

## 📂 GitHub Repository

**Source Code:**
https://github.com/Sarthak-Rajvaidya/heart-disease-predictor

---

## 📌 Project Overview

The Heart Disease Prediction System is a Machine Learning web application developed using Python, Scikit-Learn, and Streamlit.

The application predicts the likelihood of heart disease based on patient health parameters and allows users to compare predictions across multiple Machine Learning classification algorithms.

This project demonstrates the complete Machine Learning workflow including:

* Data Preprocessing
* Feature Engineering
* Model Training
* Model Evaluation
* Prediction System Development
* Web Application Deployment

---

## 🎯 Objectives

* Predict the presence of heart disease using patient health data.
* Compare the performance of multiple classification algorithms.
* Provide an easy-to-use web interface for prediction.
* Demonstrate practical implementation of Machine Learning concepts.

---

## 🚀 Features

✅ Interactive Streamlit Web Application

✅ Real-Time Heart Disease Prediction

✅ Multiple Machine Learning Algorithms

✅ User-Friendly Interface

✅ Fast Prediction Results

✅ Cloud Deployment using Streamlit Community Cloud

✅ Open Source Project

---

## 🧠 Machine Learning Algorithms Used

The following classification algorithms have been implemented and evaluated:

1. Logistic Regression
2. Decision Tree Classifier
3. Random Forest Classifier
4. Support Vector Machine (SVM)
5. Gaussian Naive Bayes
6. K-Nearest Neighbors (KNN)

---

## 📊 Dataset Features

The model is trained using the following medical parameters:

| Feature        | Description                          |
| -------------- | ------------------------------------ |
| Age            | Age of Patient                       |
| Sex            | Gender of Patient                    |
| ChestPainType  | Type of Chest Pain                   |
| RestingBP      | Resting Blood Pressure               |
| Cholesterol    | Serum Cholesterol                    |
| FastingBS      | Fasting Blood Sugar                  |
| RestingECG     | Resting Electrocardiographic Results |
| MaxHR          | Maximum Heart Rate Achieved          |
| ExerciseAngina | Exercise-Induced Angina              |
| Oldpeak        | ST Depression Induced by Exercise    |
| ST_Slope       | Slope of Peak Exercise ST Segment    |

### Target Variable

**HeartDisease**

* 0 → No Heart Disease
* 1 → Heart Disease Detected

---

## 🏗️ Project Architecture

```text
Patient Input
      │
      ▼
Data Preprocessing
      │
      ▼
Machine Learning Models
      │
 ┌────┼────┬────┬────┬────┬────┐
 │ LR │ DT │ RF │SVM │ NB │KNN │
 └────┼────┴────┴────┴────┴────┘
      │
      ▼
Prediction
      │
      ▼
Streamlit Web Interface
```

---

## 💻 Technologies Used

### Programming Language

* Python

### Machine Learning Libraries

* Scikit-Learn
* Pandas
* NumPy
* Joblib

### Visualization

* Matplotlib

### Frontend & Deployment

* Streamlit
* Streamlit Community Cloud

### Version Control

* Git
* GitHub

---

## 📁 Project Structure

```text
heart-disease-predictor
│
├── app.py
├── train_model.py
├── heart.csv
├── requirements.txt
├── README.md
│
└── models
    ├── LogisticRegression.pkl
    ├── DecisionTree.pkl
    ├── RandomForest.pkl
    ├── SVM.pkl
    ├── NaiveBayes.pkl
    └── KNN.pkl
```

---

## ⚙️ Installation Guide

### Clone Repository

```bash
git clone https://github.com/Sarthak-Rajvaidya/heart-disease-predictor.git
```

### Navigate to Project Folder

```bash
cd heart-disease-predictor
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Application

```bash
python -m streamlit run app.py
```

---

## 🌐 Deployment

The application is deployed on Streamlit Community Cloud.

Live Application:

https://heart-disease-predictor-rwfdvdprbhyfakzd5qh5og.streamlit.app/

---

## 📈 Machine Learning Workflow

1. Load Dataset
2. Data Cleaning
3. Label Encoding
4. Feature Selection
5. Train-Test Split
6. Model Training
7. Model Evaluation
8. Model Saving using Joblib
9. Streamlit Integration
10. Cloud Deployment

---

## 🔍 Future Enhancements

* Deep Learning-Based Prediction
* Explainable AI (XAI)
* Prediction Report Generation
* Patient History Tracking
* Cloud Database Integration
* Authentication System
* Medical Recommendation Module
* Data Visualization Dashboard

---

## 🎓 Learning Outcomes

Through this project, the following Machine Learning concepts were implemented:

* Supervised Learning
* Classification Algorithms
* Feature Encoding
* Model Evaluation
* Accuracy Comparison
* Model Serialization
* Web Application Development
* Cloud Deployment

---

## 👨‍💻 Author

### Sarthak Rajvaidya

Computer Science Student

Interested in:

* Machine Learning
* Artificial Intelligence
* Data Science
* Software Development
* Cloud Computing

GitHub Profile:

https://github.com/Sarthak-Rajvaidya

---

## ⭐ Support

If you found this project useful, consider giving the repository a star on GitHub.

---

## 📜 License

This project is developed for educational and learning purposes.
