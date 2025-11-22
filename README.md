Network Traffic Monitoring and Analysis in Cloud Environments
Using Machine Learning & Flask-Based Real-Time Detection
📌 Overview

This project focuses on detecting malicious network traffic in cloud environments using machine learning techniques.
Cloud servers generate massive volumes of traffic, making manual monitoring difficult and slow.
To address this, we analyze the CICIDS2018 dataset, preprocess it, train multiple ML models, combine them using an Ensemble Voting Classifier, and deploy the final model using a Flask web application for real-time attack prediction.

🔽 Dataset Download (CICIDS2018)

You can download the dataset from the official Canadian Institute for Cybersecurity website:

🔗 CICIDS2018 Dataset Download:
https://www.unb.ca/cic/datasets/ids-2018.html

🎯 Project Objectives

Monitor cloud network traffic efficiently.

Detect whether traffic is Benign or belongs to attack categories such as:

DDoS-HULK

DDoS-HOIC

Botnet Traffic

Infiltration Attacks

Train and evaluate ML models on CICIDS2018 dataset.

Build a real-time prediction system using a Flask web interface.

Visualize attack distribution and model performance.

📂 Dataset Used – CICIDS2018

A widely used benchmark dataset for intrusion detection.

Contains real-world cloud-based traffic simulations.

Includes benign flows and multiple cyber-attacks.

Contains 16,233,002 network flow records with 80+ features.

🔧 Technologies & Tools Used
Programming

Python

Libraries

Pandas

NumPy

Scikit-learn

XGBoost

LightGBM

Joblib

Matplotlib / Seaborn

Flask

Deployment

Flask Web Framework

HTML / CSS for UI

🧹 Data Preprocessing

Converted numeric columns

Replaced missing & infinite values

Normalized key features

Encoded attack labels using LabelEncoder

Split data into Train/Test sets

🤖 Machine Learning Models
Models Trained:

Random Forest

XGBoost

LightGBM

Ensemble Approach:

A Voting Classifier combines all three to improve:
✔ Accuracy
✔ Stability
✔ Attack classification reliability

The final ensemble model is saved as a .pkl file using Joblib.

🖥 Flask Web Application

The Flask app allows real-time prediction:

User inputs flow features (Flow Duration, Fwd Packets, IAT, etc.).

Flask preprocesses the input.

Loads the saved .pkl model.

Predicts Benign or Attack Type.

Displays the result on the web page.

📊 Visualizations

The project includes:

Attack Distribution Pie Chart

Correlation Heatmap

Confusion Matrix

Model Accuracy & Metrics

📈 Results

Ensemble model achieved high accuracy.

Effectively classified:

DDoS-HULK

DDoS-HOIC

Botnet

Infiltration

Real-time prediction works smoothly with Flask.
🖥 How to Run
pip install -r requirements.txt
python app.py


Open in browser:

http://127.0.0.1:5000/
