# 🛡️ AI-Driven DDoS Detection & Real-Time Network Traffic Monitoring

### Machine Learning-Based Intrusion Detection System (IDS)

**Project Domain:** Network Security | Threat Detection | Machine Learning

**Dataset:** CICDDoS2019

**Dataset Size:** 3,591,694 Network Flow Records × 17 Columns

**Technologies:** Python | Scikit-learn | Pandas | NumPy | SMOTE | Scapy

**Author:** Kingsley Kwakye

---

## 📋 1. Project Overview

This project demonstrates the development of a machine learning-based Intrusion Detection System (IDS) designed to identify Distributed Denial-of-Service (DDoS) attacks through network traffic analysis.

Using the CICDDoS2019 dataset, I developed a comprehensive Python-based machine learning pipeline for processing large-scale network traffic, engineering security-relevant features, addressing class imbalance, and detecting malicious network activity.

The project evaluates two supervised machine learning algorithms:

- Random Forest Classifier
- Logistic Regression

The trained Random Forest classifier was also integrated into a Scapy-based network monitoring workflow to explore automated DDoS detection using captured network packets.

### 🏆 Key Achievements

- Processed approximately **3.59 million network flow records**.
- Developed and evaluated DDoS classification models.
- Applied SMOTE to address imbalanced traffic classes.
- Engineered packet rate and source IP entropy features.
- Achieved a reported **ROC-AUC of 1.000** using Random Forest.
- Evaluated model performance using confusion matrices and ROC curves.
- Implemented a Scapy-based packet monitoring and detection workflow.

> **Note:** Model performance reflects evaluation on the CICDDoS2019 laboratory dataset. Additional testing is required to determine effectiveness in production networks.

---

## 🎯 2. Project Objectives

The primary objectives were to:

1. Analyze large-scale network traffic datasets.
2. Identify patterns associated with DDoS attacks.
3. Develop an automated machine learning preprocessing pipeline.
4. Address class imbalance using SMOTE.
5. Engineer network traffic features for improved detection.
6. Train and compare Random Forest and Logistic Regression models.
7. Evaluate classification performance using standard machine learning metrics.
8. Explore real-time network traffic monitoring using Scapy.

---

## 🛠️ 3. Tools & Technologies

| Technology | Purpose |
|------------|---------|
| Python | Security automation and machine learning development |
| Pandas | Data manipulation and preprocessing |
| NumPy | Numerical processing and feature calculations |
| Scikit-learn | Model training and evaluation |
| Imbalanced-learn (SMOTE) | Addressing class imbalance |
| Scapy | Network packet capture and analysis |
| Matplotlib | Performance visualization |
| Jupyter Notebook | Model development and experimentation |
| CICDDoS2019 | Network intrusion detection dataset |

---

## 🌐 4. Dataset Description

The project used the **CICDDoS2019 dataset**, containing network traffic associated with various Distributed Denial-of-Service attacks and legitimate network activity.

### Attack Types Considered

- DrDoS attacks
- SYN Flood
- UDP-Lag
- MSSQL
- SSDP
- LDAP
- WebDDoS

### Dataset Characteristics

| Attribute | Description |
|-----------|-------------|
| Dataset | CICDDoS2019 |
| Original Dataset | Over 50 million records |
| Processed Dataset | 3,591,694 records |
| Columns | 17 |
| Classification | Binary |
| Attack Label | 1 |
| Benign Label | 0 |
| Training Split | 80% |
| Testing Split | 20% |

The dataset was reduced to accommodate available computing resources while retaining samples from multiple traffic categories.

---

## ⚙️ 5. Data Preprocessing & Engineering

A data preprocessing pipeline was developed to prepare the network traffic records for machine learning.

### 5.1 Dataset Loading

- Loaded CSV files recursively from multiple dataset directories.
- Limited ingestion to 200,000 records per CSV file.
- Combined the selected records into a unified dataset.
- Assigned binary classification labels to attack and benign traffic.

### 5.2 Data Cleaning

Performed the following preprocessing operations:

- Replaced missing numerical values with column means.
- Replaced infinite values with column maxima.
- Encoded protocol values using LabelEncoder.
- Normalized numerical features using MinMaxScaler.
- Removed non-numeric identifiers where required for model training.

### 5.3 Class Imbalance Handling

The dataset contained significant differences in traffic class representation.

For example:

- Some attack categories contained more than 480,000 samples.
- WebDDoS contained approximately 421 samples.
- Benign traffic was underrepresented.

To address these challenges:

- Applied stratified train/test splitting.
- Removed incompatible non-numeric columns.
- Used Synthetic Minority Over-sampling Technique (SMOTE).
- Prepared numerical features for classification.

**Important Consideration:**

SMOTE should be applied only to training data to prevent information leakage into the test set.

---

## 🧪 6. Feature Engineering

Feature engineering was used to transform raw network traffic information into meaningful indicators of suspicious activity.

### 6.1 Packet Rate

**Formula:**

Packet Rate = Packet Count / Flow Duration (Seconds)

**Purpose:**

Measures the number of packets transmitted per second.

This feature helps identify:

- Sudden traffic spikes
- High-volume packet floods
- Abnormally intensive network activity
- Potential DDoS traffic patterns

**Key Finding:**

Packet Rate was identified as the most impactful engineered feature in the lab analysis.

### 6.2 Source IP Entropy

**Formula:**

H = -Σ p(i) × log₂(p(i))

Where:

- H represents source IP entropy.
- p(i) represents the proportion of traffic associated with a source IP.

**Purpose:**

Measures the diversity of incoming source IP addresses associated with a destination.

This feature supports the analysis of:

- Distributed traffic sources
- Unusual source address diversity
- Potential reflection and amplification patterns
- Network traffic anomalies

---

## 🤖 7. Machine Learning Model Development

Two supervised classification algorithms were trained and evaluated.

### 7.1 Random Forest Classifier

**Configuration:**

- Algorithm: Random Forest
- Number of Estimators: 100
- Dataset Split: 80/20
- Classification: Binary

**Reported Performance:**

| Metric | Result |
|--------|--------|
| ROC-AUC | 1.000 |
| Precision | ~1.00 |
| Recall | ~1.00 |
| F1-Score | ~1.00 |

The Random Forest model demonstrated near-perfect classification performance on the evaluated dataset.

### 7.2 Logistic Regression

**Configuration:**

- Algorithm: Logistic Regression
- Maximum Iterations: 1,000
- Classification: Binary

**Reported Performance:**

| Metric | Result |
|--------|--------|
| ROC-AUC | 0.934 |
| Precision | ~0.93 |
| Recall | ~0.93 |
| F1-Score | ~0.93 |

Logistic Regression provided a baseline for evaluating the performance of the Random Forest classifier.

---

## 📊 8. Model Evaluation & Results

Both models were evaluated using classification metrics and ROC curve analysis.

### Model Performance Comparison

| Evaluation Metric | Random Forest | Logistic Regression |
|-------------------|---------------|---------------------|
| Precision | ~1.00 | ~0.93 |
| Recall | ~1.00 | ~0.93 |
| F1-Score | ~1.00 | ~0.93 |
| ROC-AUC | 1.000 | 0.934 |

### Confusion Matrix Analysis

The reported Random Forest confusion matrix contained:

- 711,865 correctly classified attack flows.
- 6,474 correctly classified benign flows.
- No misclassified observations in the displayed matrix.

**Interpretation:**

The Random Forest classifier outperformed Logistic Regression on the evaluated dataset.

Its performance suggests that tree-based ensemble methods can effectively capture complex relationships between network traffic characteristics.

However, near-perfect results require further validation, particularly to rule out data leakage, sampling bias, and overfitting.

---

## 🚨 9. Real-Time DDoS Detection Using Scapy

A Scapy-based packet monitoring pipeline was implemented to explore the application of the trained machine learning classifier to captured network traffic.

### Detection Workflow

**Step 1: Packet Capture**

- Captured network packets using Scapy.
- Processed packet batches containing 200 packets.
- Used a controlled traffic environment for testing.

**Step 2: Feature Extraction**

Extracted features including:

- Packet Rate
- Source IP Entropy
- Protocol
- Flow Duration

**Step 3: Feature Alignment**

Prepared the extracted features to match the expected machine learning model inputs.

**Step 4: Model Prediction**

Passed the processed network traffic features to the trained Random Forest classifier.

**Step 5: Detection Output**

The monitoring workflow produced console-based predictions indicating whether analyzed traffic appeared normal or suspicious.

### Implementation Considerations

Real-time detection requires consistent feature definitions between training data and captured packets.

Further development should validate feature compatibility, preprocessing consistency, detection thresholds, and performance under realistic network conditions.

---

## 📂 10. Project Files

The repository is organized to support technical review and reproducibility.

| File | Description |
|------|-------------|
| README.md | Project documentation |
| ddos_eda.ipynb | Exploratory analysis and model evaluation |
| ddos_detection_model.py | DDoS classification and monitoring implementation |
| images/ | Model evaluation screenshots and plots |

### Project Visualizations

**Confusion Matrix**

![Random Forest Confusion Matrix](images/confusion_matrix.png)

**ROC Curve**

![DDoS Detection ROC Curve](images/roc_curve.png)

*Images will display when the corresponding files are uploaded to the images directory.*

---

## 💡 11. Skills Demonstrated

### Network Security
- Network Traffic Analysis
- DDoS Detection
- Intrusion Detection Systems
- Security Monitoring
- Packet Analysis

### Machine Learning
- Random Forest Classification
- Logistic Regression
- Supervised Learning
- Feature Engineering
- Classification Evaluation
- Class Imbalance Management

### Python & Security Automation
- Python Programming
- Security Data Preprocessing
- Network Packet Capture
- Scapy Automation
- Automated Traffic Classification

### Security Operations
- Threat Detection
- Network Anomaly Analysis
- Security Analytics
- Intrusion Investigation
- Detection Model Validation

---

## 🔬 12. Project Challenges & Solutions

### Challenge 1: Large Dataset Processing

**Problem:** The original dataset contained over 50 million records, creating memory limitations.

**Solution:** Implemented controlled CSV ingestion and reduced the working dataset to approximately 3.59 million records.

### Challenge 2: Imbalanced Network Traffic

**Problem:** Certain traffic categories were significantly underrepresented.

**Solution:** Applied SMOTE and stratified sampling techniques to improve training data representation.

### Challenge 3: Non-Numeric Features

**Problem:** Some dataset fields were incompatible with numerical machine learning operations.

**Solution:** Encoded categorical features and excluded incompatible identifiers during model preparation.

### Challenge 4: Live Traffic Classification

**Problem:** Packet capture data required transformation before it could be used for model predictions.

**Solution:** Developed a feature extraction and alignment workflow connecting Scapy network monitoring with the Random Forest classifier.

---

## ✅ 13. Key Project Outcomes

Through this project, I:

- Developed a Python-based DDoS classification workflow.
- Processed millions of network traffic observations.
- Applied feature engineering to improve network traffic analysis.
- Addressed significant class imbalance.
- Compared supervised machine learning algorithms.
- Achieved a reported ROC-AUC of 1.000 using Random Forest.
- Explored automated network monitoring using Scapy.
- Documented# 🚀 14. Future Improvements

Potential improvements include:

1. Evaluate the classifier using additional independent datasets.
2. Validate SMOTE and preprocessing within the training pipeline.
3. Conduct cross-validation and hyperparameter tuning.
4. Investigate false-positive rates under realistic network conditions.
5. Improve real-time feature extraction and model compatibility.
6. Introduce structured logging and automated alerting.
7. Explore integration with Splunk or another SIEM platform.
8. Test performance against previously unseen DDoS traffic patterns.

---

## 🎓 15. Key Takeaways

This project demonstrates the application of machine learning and Python automation to network security threat detection.

It strengthened my practical understanding of large-scale security data processing, feature engineering, intrusion detection, classification algorithms, and automated network monitoring.

The project also highlights the importance of validating machine learning models before deploying them into operational cybersecurity environments.

**Career-Relevant Skills:**

- SOC Analyst
- Security Analyst
- Network Security Analyst
- Cybersecurity Analyst
- Security Automation
- Threat Detection Engineering

---

## 👨‍💻 Author

**Kingsley Kwakye**

Cybersecurity & Artificial Intelligence Graduate

**Career Focus:** SOC Analyst | Security Analyst | Cybersecurity Analyst

**LinkedIn:** [linkedin.com/in/kingsleykwakye](https://linkedin.com/in/kingsleykwakye)

**GitHub:** [github.com/kingkwakye86-bit](https://github.com/kingkwakye86-bit)

---

**Disclaimer:** This project was developed in a controlled educational environment using cybersecurity research datasets. Reported machine learning performance represents laboratory evaluation and does not guarantee equivalent results in production networks.
