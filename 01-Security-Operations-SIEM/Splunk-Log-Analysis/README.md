# 🛡️ Digital Forensics and Intrusion Detection with Splunk AI Toolkit

## 📌 Project Overview

This project demonstrates the application of **Splunk Enterprise** and the **Splunk Machine Learning Toolkit (MLTK)** to cybersecurity investigations, threat detection, and network intrusion analysis.

The lab explored supervised machine learning techniques, including **Random Forest Classification** and **Linear Regression**, to analyze security datasets, identify malware-related network activity, predict remote-access usage, and detect Distributed Denial-of-Service (DDoS) attacks.

The project highlights how SIEM technologies and machine learning can support Security Operations Center (SOC) activities through automated security analytics and data-driven threat detection.

---

## 🎯 Project Objectives

- Install and configure Splunk Enterprise and the Machine Learning Toolkit.
- Explore machine learning workflows within the Splunk environment.
- Implement malware traffic classification using Random Forest.
- Predict remote-access activity using Linear Regression.
- Develop a machine learning-based DDoS detection model.
- Evaluate classification and regression model performance.
- Apply security analytics techniques to network traffic investigation.

---

## 🛠️ Tools & Technologies

| Technology | Purpose |
|------------|---------|
| Splunk Enterprise | Security data analysis and investigation |
| Splunk Machine Learning Toolkit | Machine learning model development and evaluation |
| Python for Scientific Computing Add-on | Python-based scientific computing support |
| Pandas | Data preprocessing and manipulation |
| NumPy | Numerical data processing |
| SciPy | Statistical and scientific computing |
| Scikit-learn | Machine learning algorithms and evaluation |
| CIC IDS 2017 | Network traffic dataset for intrusion detection |

---

## 🔍 Project Methodology

### 1. Splunk Enterprise and Machine Learning Environment

Configured Splunk Enterprise and installed the required machine learning components.

**Activities performed:**
- Installed Splunk Enterprise.
- Configured the Splunk Machine Learning Toolkit.
- Installed the Python for Scientific Computing Add-on.
- Explored available classification and regression workflows.
- Used Splunk's machine learning interface to analyze cybersecurity datasets.

---

### 2. Malware Traffic Classification

**Objective:** Identify malware-associated network traffic using supervised machine learning.

Developed a Random Forest classification model using approximately **50,000 firewall traffic records**.

**Features analyzed:**
- Network packet counts
- Traffic byte counts
- Destination ports
- Other firewall traffic characteristics

**Target Variable:** `used_by_malware`

#### Model Performance

| Metric | Result |
|--------|--------|
| Accuracy | 99% |
| Precision | 99% |
| Recall | 99% |
| F1-Score | 99% |

**Outcome:**

The Random Forest model achieved strong classification performance, demonstrating its ability to distinguish malware-associated traffic from benign network activity within the evaluated dataset.

---

### 3. Remote-Access Usage Prediction

**Objective:** Predict remote-access activity based on application usage patterns.

Implemented a Linear Regression model to analyze relationships between remote-access usage and organizational application activity.

**Input Features:**
- CRM
- HR1
- Webmail
- CloudDrive

#### Model Performance

| Metric | Result |
|--------|--------|
| R² Score | 0.9372 |
| Explained Variance | 93.72% |
| Root Mean Squared Error (RMSE) | 64.13 |

**Outcome:**

The model explained approximately **93.7% of the variation** in remote-access usage within the evaluated data.

This exercise demonstrated how regression analysis can support behavioral analytics and the identification of unusual usage patterns requiring further investigation.

---

### 4. DDoS Intrusion Detection

**Objective:** Detect Distributed Denial-of-Service attacks using network traffic analysis and machine learning.

Used the **CIC IDS 2017 Friday Afternoon DDoS dataset**, containing labeled benign and DDoS network traffic.

#### Data Preprocessing

- Selected relevant numerical network-flow features.
- Removed invalid and infinite values.
- Handled missing data.
- Encoded categorical traffic labels.
- Prepared the dataset for machine learning classification.

#### Model Development

Used Splunk Smart Prediction to select a Random Forest classification approach for distinguishing benign traffic from DDoS attacks.

#### Model Performance

| Metric | Result |
|--------|--------|
| Testing Accuracy | 99.95% |
| Precision | >99.9% |
| Recall | >99.9% |
| F1-Score | >99.9% |

**Outcome:**

The model demonstrated strong classification performance with very low false-positive and false-negative rates on the evaluated dataset.

The confusion matrix provided additional evidence of the model's ability to distinguish benign network activity from DDoS traffic.

---

## 📊 Key Project Results

The project demonstrated three machine learning applications within the Splunk environment:

| Security Application | Algorithm | Key Result |
|----------------------|-----------|------------|
| Malware Traffic Classification | Random Forest | 99% Accuracy |
| Remote-Access Usage Prediction | Linear Regression | R² = 0.9372 |
| DDoS Intrusion Detection | Random Forest | 99.95% Testing Accuracy |

**Note:** These results reflect performance on the lab datasets and do not establish equivalent detection accuracy in production environments.

---

## 💡 Skills Demonstrated

### Security Operations
- SIEM Operations
- Security Monitoring
- Threat Detection
- Digital Forensics
- Security Analytics
- Intrusion Detection
- Network Traffic Investigation

### Machine Learning & Data Analytics
- Supervised Machine Learning
- Random Forest Classification
- Linear Regression
- Data Cleaning and Preprocessing
- Feature Analysis
- Model Training and Evaluation
- Confusion Matrix Interpretation

### Technical Tools
- Splunk Enterprise
- Splunk Machine Learning Toolkit
- Python
- Pandas
- NumPy
- SciPy
- Scikit-learn

---

## 🔐 Security Analysis

The project demonstrates how machine learning can complement traditional SIEM capabilities by identifying patterns in security datasets.

**Key observations:**

1. Random Forest classification achieved strong results for malware-associated traffic detection.
2. Linear Regression successfully modeled remote-access usage patterns.
3. Network-flow features provided useful information for identifying DDoS activity.
4. Splunk's Machine Learning Toolkit supported the development and evaluation of predictive security analytics models.

Although the models achieved high performance on the evaluated datasets, production implementation would require additional validation, including testing on unseen network environments, monitoring false-positive rates, and evaluating model performance over time.

---

## ✅ Key Takeaways

This project strengthened my practical understanding of integrating machine learning with Splunk Enterprise for cybersecurity investigations and threat detection.

Through classification, regression, data preprocessing, and model evaluation, I gained experience applying data-driven techniques to network security analysis.

The project demonstrates technical skills relevant to **SOC Analysts, Security Analysts, Cybersecurity Analysts, and Security Analytics professionals**, particularly in SIEM operations, intrusion detection, and threat investigation.

---

## 👨‍💻 Author

**Kingsley Kwakye**

Cybersecurity & Artificial Intelligence Graduate

**Career Focus:** SOC Analyst | Security Analyst | Cybersecurity Analyst

**LinkedIn:** [linkedin.com/in/kingsleykwakye](https://linkedin.com/in/kingsleykwakye)

**GitHub:** https://github.com/kingkwakye86-bit
