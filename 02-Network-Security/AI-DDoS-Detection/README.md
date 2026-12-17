# AI-Powered DDoS Detection Using Machine Learning

## 📌 Project Overview

This project demonstrates the development of a machine learning-based intrusion detection system designed to identify Distributed Denial-of-Service (DDoS) attacks using the CICDDoS2019 dataset.

Using Python, Random Forest, Logistic Regression, and network traffic analysis techniques, I developed and evaluated classification models to distinguish malicious traffic from legitimate network activity.

The project also explored real-time network monitoring using Scapy, demonstrating how machine learning can support automated threat detection in cybersecurity operations.

## 🎯 Objectives

- Analyze network traffic to identify DDoS attacks.
- Preprocess and clean large cybersecurity datasets.
- Engineer network traffic features for intrusion detection.
- Train and compare machine learning classification models.
- Evaluate detection accuracy using security performance metrics.
- Implement a Scapy-based network monitoring pipeline.

## 🛠️ Tools & Technologies

- **Programming:** Python
- **Machine Learning:** Scikit-learn, Random Forest, Logistic Regression
- **Data Analysis:** Pandas, NumPy
- **Network Monitoring:** Scapy
- **Development Environment:** Jupyter Notebook
- **Dataset:** CICDDoS2019

## 🔍 Key Activities

### 1. Network Traffic Preprocessing
- Processed approximately 3.59 million network traffic records.
- Cleaned missing and invalid values.
- Normalized numerical features.
- Addressed class imbalance using SMOTE.

### 2. Feature Engineering
Developed network traffic features to improve DDoS detection:

- **Packet Rate:** Measures traffic intensity.
- **Source IP Entropy:** Analyzes the diversity of incoming traffic sources.
- **Flow Duration:** Examines network connection characteristics.

### 3. Machine Learning Model Development
Trained and evaluated two classification algorithms:

**Random Forest**
- ROC-AUC: 1.000
- Precision: Approximately 99–100%
- Recall: Approximately 99–100%
- F1-Score: Approximately 99–100%

**Logistic Regression**
- ROC-AUC: 0.934
- Precision: Approximately 93%
- Recall: Approximately 93%
- F1-Score: Approximately 93%

### 4. Real-Time Network Monitoring
Implemented a Scapy-based packet capture and classification pipeline to explore automated detection of suspicious network traffic.

## 📊 Results

The Random Forest classifier demonstrated superior performance compared with Logistic Regression, achieving near-perfect classification metrics on the evaluated dataset.

Feature engineering, particularly packet rate analysis, contributed significantly to distinguishing benign traffic from DDoS activity.

These results demonstrate the potential of machine learning to support network intrusion detection. Further testing on unseen traffic would be needed to evaluate real-world deployment performance.

## 💡 Skills Demonstrated

- Network Security Monitoring
- DDoS Attack Detection
- Intrusion Detection Systems (IDS)
- Python Security Automation
- Machine Learning for Cybersecurity
- Network Traffic Analysis
- Data Preprocessing and Feature Engineering
- Threat Detection and Security Analytics
- Model Evaluation and Performance Analysis

## ✅ Conclusion

This project strengthened my practical understanding of how machine learning can enhance cybersecurity threat detection.

By combining network traffic analysis, Python automation, and predictive modeling, I demonstrated skills relevant to SOC operations, security monitoring, and network defense.
