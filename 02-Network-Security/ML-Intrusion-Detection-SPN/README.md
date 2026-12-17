# 🛡️ Machine Learning-Based Intrusion Detection Using Sum-Product Networks (SPN)

## 📌 Project Overview

This project demonstrates the implementation of an anomaly-based Intrusion Detection System (IDS) using Sum-Product Networks (SPNs), a probabilistic machine learning approach for analyzing network traffic and identifying suspicious activity.

Using Python and the CIC-IDS-2017 dataset, I developed a custom SPN-based detection model that analyzes network flow characteristics, computes probability-based likelihood scores, and identifies potential DDoS-related anomalies.

The project achieved **98.20% reported detection accuracy** in the lab evaluation, demonstrating the application of probabilistic modeling techniques to cybersecurity threat detection.

## 🎯 Project Objectives

- Develop a machine learning-based Intrusion Detection System.
- Implement a custom Sum-Product Network architecture.
- Analyze network traffic from the CIC-IDS-2017 dataset.
- Perform data cleaning, preprocessing, and feature standardization.
- Calculate probabilistic likelihood scores for network activity.
- Detect anomalies using likelihood-based thresholds.
- Evaluate the model's detection performance.

## 🛠️ Tools & Technologies

- **Programming Language:** Python
- **Machine Learning:** Sum-Product Networks (SPN)
- **Data Analysis:** NumPy, Pandas
- **Dataset:** CIC-IDS-2017
- **Detection Method:** Probabilistic Anomaly Detection
- **Statistical Techniques:** Gaussian Distributions, Z-Score Normalization, Log-Likelihood Analysis

## 🔍 Methodology

### 1. Dataset Preparation

Used the CIC-IDS-2017 Friday Afternoon DDoS dataset containing network flow information.

Key preprocessing activities included:

- Selecting numerical network traffic features.
- Removing missing and infinite values.
- Standardizing features using Z-score normalization.
- Splitting the dataset into 70% training and 30% testing.

### 2. SPN Model Development

Implemented a custom probabilistic model consisting of:

- Gaussian leaf nodes for modeling network traffic features.
- A weighted sum node for combining feature likelihoods.
- Log-likelihood calculations for evaluating network traffic patterns.

The custom implementation avoided compatibility issues associated with external SPN libraries.

### 3. Anomaly Detection

Developed a likelihood-based anomaly detection mechanism.

- Calculated likelihood scores for network traffic samples.
- Established a statistical detection threshold.
- Flagged samples below the threshold as anomalies.
- Evaluated detection results against the dataset labels.

### 4. Model Evaluation

The model was evaluated using network traffic from the CIC-IDS-2017 DDoS capture.

**Reported Results:**

- **Detection Accuracy:** 98.20%
- **Detection Approach:** Likelihood-Based Anomaly Detection
- **Model Architecture:** Custom Gaussian SPN
- **Training/Test Split:** 70% / 30%

**Evaluation Limitation:** The lab report describes the evaluation data as containing only DDoS attack traffic. Therefore, the reported accuracy does not establish the model's ability to distinguish malicious traffic from benign traffic or measure its false-positive rate on normal network activity.

## 💡 Skills Demonstrated

- Intrusion Detection Systems (IDS)
- Network Traffic Analysis
- Machine Learning for Cybersecurity
- Python Programming
- Probabilistic Modeling
- Anomaly Detection
- DDoS Traffic Analysis
- Data Cleaning and Preprocessing
- Statistical Threat Detection
- Model Evaluation

## 📊 Project Results

The custom SPN implementation successfully generated likelihood scores and identified anomalous traffic patterns within the evaluated DDoS dataset.

The experiment demonstrated how probabilistic machine learning can support network security analysis without relying on complex external deep learning frameworks.

## ✅ Key Takeaways

This project strengthened my understanding of machine learning applications in cybersecurity, particularly probabilistic modeling for network anomaly detection.

It also provided practical experience in implementing custom detection algorithms, preprocessing network traffic datasets, and evaluating machine learning models.

These skills are relevant to Security Operations Center (SOC) monitoring, network security analysis, intrusion detection, and cybersecurity research.

## 🚀 Future Improvements

- Evaluate the model using both benign and malicious network traffic.
- Calculate precision, recall, F1-score, and false-positive rates.
- Compare SPN performance against Random Forest and other classifiers.
- Explore more advanced SPN architectures.
- Investigate integration with SIEM platforms for security monitoring.
