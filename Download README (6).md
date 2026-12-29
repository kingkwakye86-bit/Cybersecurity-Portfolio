# 🌡️ IoT Telemetry Anomaly Detection: Decision Tree vs. Random Forest

**Domain:** IoT Security | Machine Learning | Anomaly Detection  
**Dataset:** `IoT_data.csv` (3,000 telemetry records)  
**Tools:** Python, Pandas, scikit-learn, Jupyter Notebook  
**Models:** Decision Tree and Random Forest

## 📋 Project Overview

This project evaluates two supervised machine learning classifiers for identifying anomalies in **Internet of Things (IoT) device telemetry**. Using temperature, humidity, device usage, and signal-strength measurements, the analysis compares a **Decision Tree** with a **Random Forest** under a consistent train/test split and maximum tree depth.

The central finding is that **high overall accuracy did not translate into effective anomaly detection**: both models missed every anomalous event in the held-out test set. The project illustrates why class-specific recall, confusion matrices, and false-negative analysis are essential in cybersecurity machine learning.

## 📊 Dataset Summary & Exploratory Analysis

| Dataset Property | Value |
|---|---|
| Total records | **3,000** |
| Input features | **4** |
| Target | `Anomaly` (binary: `0` normal, `1` anomaly) |
| Training set | **2,400 records (80%)** |
| Test set | **600 records (20%)** |
| Split method | Stratified, `random_state=42` |
| Normal records | **2,569 (85.6%)** |
| Anomaly records | **431 (14.4%)** |

### Feature Statistics

| Feature | Type | Mean | Std. Dev. | Minimum | Median | Maximum |
|---|---|---:|---:|---:|---:|---:|
| `Temperature` | `float64` | 27.50 | 7.29 | 15.00 | 27.63 | 39.99 |
| `Humidity` | `float64` | 54.60 | 20.12 | 20.00 | 54.16 | 89.97 |
| `Device_Usage` | `int64` | 50.75 | 29.13 | 0 | 52.00 | 100 |
| `Signal_Strength` | `int64` | 3.06 | 1.42 | 1 | 3.00 | 5 |

## ⚙️ Model Configurations

Both classifiers use `max_depth=5` to support a controlled baseline comparison.

```python
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier

# Single-tree baseline
dt_model = DecisionTreeClassifier(max_depth=5, random_state=42)

# Ensemble baseline
rf_model = RandomForestClassifier(
    n_estimators=100,
    max_depth=5,
    random_state=42
)
```

**Evaluation setup:** An 80/20 stratified split, with model results reported for the **600-record test set**.

## 📈 Evaluation Results

### Classifier Performance

| Metric | Decision Tree | Random Forest |
|---|---:|---:|
| **Accuracy** | **85.50%** | **85.67%** |
| Normal precision | 0.86 | 0.86 |
| Normal recall | 1.00* | 1.00 |
| Normal F1 | 0.92 | 0.92 |
| **Anomaly precision** | **0.00** | **0.00** |
| **Anomaly recall** | **0.00** | **0.00** |
| **Anomaly F1** | **0.00** | **0.00** |

*Decision Tree normal recall is 513/514 ≈ 0.998, which rounds to 1.00 at two decimal places.*

### Confusion Matrix Counts

| Prediction Outcome | Decision Tree | Random Forest |
|---|---:|---:|
| True negatives (normal correctly identified) | 513 | 514 |
| False positives (normal flagged as anomaly) | 1 | 0 |
| **False negatives (anomalies missed)** | **86** | **86** |
| **True positives (anomalies detected)** | **0** | **0** |
| Total test records | 600 | 600 |

### Main Finding: Accuracy Is Misleading

The test set contains **514 normal records** and **86 anomalies**. A classifier that labels every record as normal would achieve:

**Majority-class baseline accuracy = 514 / 600 = 85.67%.**

- **Decision Tree:** Correctly classified 513 normal records, incorrectly flagged 1 normal record, and missed all 86 anomalies.
- **Random Forest:** Classified all 514 normal records correctly, but also missed all 86 anomalies.
- **Both models:** **0% anomaly recall** and **100% false-negative rate** for the anomalous test class.

The Random Forest achieved slightly higher accuracy by avoiding one false positive, **not by improving anomaly detection**. One test split does not establish that it has lower variance or better generalization across datasets.

## 🛡️ Security & Machine Learning Takeaways

### 1. Prioritize Anomaly Recall

For a detection system, missing anomalous events can be more consequential than a small change in overall accuracy. Always report **anomaly recall, precision, F1, false negatives, and confusion matrices**.

### 2. Address Class Imbalance

The dataset contains far more normal records than anomalous ones. Possible experiments include:

- `class_weight="balanced"`
- SMOTE or other resampling applied **only to training data**
- Alternative tree depths and hyperparameter tuning
- Evaluation with stratified cross-validation

### 3. Tune Decision Thresholds

Inspect predicted probabilities and precision-recall curves. Consider **PR-AUC**, threshold sensitivity, and the operational cost of false negatives versus false positives.

### 4. Explore Alternative Detectors

Benchmark unsupervised or semi-supervised approaches such as **Isolation Forest** or **One-Class SVM**, while recognizing that these approaches also require careful baseline selection and evaluation.

### 5. Avoid Premature Deployment

Neither baseline model should be described as production-ready because both failed to detect any anomalies in the reported test set.

## 🧰 Skills Demonstrated

- IoT telemetry exploratory data analysis
- Stratified train/test splitting
- Decision Tree and Random Forest modeling
- Imbalanced classification evaluation
- Confusion matrix and false-negative analysis
- Cybersecurity-focused interpretation of ML results
- Evidence-based model improvement planning

## 📁 Repository Contents

```text
IoT-Telemetry-Anomaly-Detection/
├── README.md
├── iot_anomaly_detection.ipynb
└── IoT_data.csv
```

> The notebook and CSV are referenced as project artifacts; this README download does not include those files. Confirm their publication permissions before uploading the dataset.

## 🎯 Portfolio Relevance

This project demonstrates analytical skills relevant to **Security Analyst, SOC Analyst, IoT Security Analyst, and junior Cybersecurity Data Analyst** roles.

**Key lesson:** A model can report approximately **86% accuracy** while failing at its primary security objective. Evaluating the minority threat class is essential.

---

*All performance values in this README are taken from the supplied project summary and have not been independently reproduced without the original dataset and notebook.*
