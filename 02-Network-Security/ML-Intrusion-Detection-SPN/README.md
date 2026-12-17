# 🧠 Probabilistic Intrusion Detection Using Sum-Product Networks (SPN)

### Custom Machine Learning-Based Network Anomaly Detection System

**Project Domain:** Network Security | Intrusion Detection | Machine Learning

**Dataset:** CIC-IDS-2017 (Friday Afternoon DDoS)

**Technologies:** Python | NumPy | Pandas | SciPy

**Author:** Kingsley Kwakye

---

## 📋 1. Project Overview

This project demonstrates the development of a custom, anomaly-based Intrusion Detection System (IDS) using a simplified Sum-Product Network (SPN) architecture.

Unlike traditional signature-based intrusion detection approaches, this project explores probabilistic modeling to identify unusual network traffic patterns through likelihood-based anomaly scoring.

Using the **CIC-IDS-2017 Friday Afternoon DDoS dataset**, I implemented a custom Gaussian-based probabilistic model designed to analyze network flow features and flag observations with unusually low likelihood scores.

The model achieved **98.20% reported accuracy** in the laboratory evaluation.

### 🏆 Key Achievements

- Implemented a custom Gaussian-based anomaly detection model.
- Developed a simplified SPN-inspired probabilistic architecture.
- Processed network traffic data from the CIC-IDS-2017 dataset.
- Applied statistical feature standardization.
- Implemented log-likelihood scoring for anomaly detection.
- Developed a statistical threshold-based detection mechanism.
- Achieved 98.20% reported accuracy in the lab evaluation.
- Avoided compatibility issues with legacy SPN frameworks.

**Important:** The evaluation described in the lab report used attack-only traffic labels. Therefore, the reported accuracy does not establish performance in distinguishing benign traffic from DDoS traffic.

---

## 🎯 2. Project Objectives

The primary objectives were to:

1. Develop a probabilistic intrusion detection model.
2. Explore Sum-Product Networks for cybersecurity applications.
3. Analyze network flow characteristics associated with DDoS activity.
4. Implement Gaussian probability distributions for network features.
5. Calculate log-likelihood scores for network traffic observations.
6. Develop a statistical threshold for anomaly classification.
7. Evaluate the model using CIC-IDS-2017 network traffic.
8. Demonstrate a Python-based implementation without relying on legacy deep learning frameworks.

---

## 🛠️ 3. Tools & Technologies

| Technology | Purpose |
|------------|---------|
| Python | Custom intrusion detection implementation |
| NumPy | Numerical processing and likelihood calculations |
| Pandas | Dataset loading, cleaning, and feature selection |
| SciPy | Statistical distributions and numerical operations |
| Jupyter Notebook | Model development and experimentation |
| CIC-IDS-2017 | Network traffic dataset for intrusion detection |

---

## 🌐 4. Dataset Description

The project used the CIC-IDS-2017 dataset, specifically:

**Friday-WorkingHours-Afternoon-DDos.pcap_ISCX.csv**

The dataset contains network traffic features collected during a DDoS scenario.

### Network Features Considered

- Flow Duration
- Total Forward Packets
- Total Backward Packets
- Packet Length Statistics
- TCP Flags
- Window Size Features
- Flow Inter-Arrival Times
- Network Traffic Statistics

### Data Preparation

- Selected numerical network traffic features.
- Removed missing values.
- Eliminated infinite values.
- Applied Z-score normalization.
- Prepared data for probabilistic modeling.

---

## 🏗️ 5. Custom SPN Architecture

A lightweight probabilistic architecture was implemented to model network traffic characteristics.

### 5.1 Gaussian Leaf Nodes

Each numerical network flow feature was modeled using a Gaussian probability distribution.

**Gaussian Distribution:**

N(x | μ, σ)

Where:

- x = observed network feature value
- μ = learned feature mean
- σ = learned feature standard deviation

The model estimated distribution parameters from training data and used them to calculate feature-level likelihoods.

### 5.2 Weighted Sum Node

Feature likelihoods were combined using a weighted sum operation.

**Key characteristics:**

- Uniform feature weights
- Gaussian probability distributions
- Log-likelihood calculations
- Log-sum-exp numerical stabilization

### 5.3 Model Design

The implementation used a simplified Gaussian likelihood aggregation approach inspired by Sum-Product Networks.

This design provided a lightweight foundation for exploring probabilistic network anomaly detection without depending on TensorFlow Probability or SPFlow.

---

## ⚙️ 6. Detection Methodology

### Step 1: Data Preprocessing

Loaded the CIC-IDS-2017 network traffic dataset and prepared the numerical features.

**Activities:**
- Selected numerical flow features.
- Removed invalid observations.
- Applied feature standardization.
- Prepared training and testing datasets.

### Step 2: Train/Test Split

Divided the dataset into:

| Dataset Partition | Percentage |
|-------------------|------------|
| Training | 70% |
| Testing | 30% |

The training partition was used to estimate feature distribution parameters.

The testing partition was used to evaluate anomaly detection results.

### Step 3: Probabilistic Model Training

For each numerical feature:

1. Calculated the mean.
2. Calculated the standard deviation.
3. Constructed a Gaussian distribution.
4. Assigned uniform weights.
5. Prepared the likelihood calculation mechanism.

### Step 4: Log-Likelihood Scoring

Calculated a likelihood score for each network traffic observation.

**Model Scoring Formula:**

LL(x) = log(Σ wᵢ × N(xᵢ | μᵢ, σᵢ))

Where:

- LL(x) = log-likelihood score
- wᵢ = weight assigned to feature i
- xᵢ = observed feature value
- μᵢ = estimated feature mean
- σᵢ = estimated feature standard deviation

Low likelihood scores indicate observations that are unusual under the learned feature distributions.

### Step 5: Statistical Thresholding

Defined an anomaly detection threshold:

**T = μ_LL − 2σ_LL**

Where:

- μ_LL = mean log-likelihood score
- σ_LL = standard deviation of log-likelihood scores
- T = anomaly detection threshold

**Detection Rule:**

- LL(x) < T → Flag as anomaly
- LL(x) ≥ T → No anomaly flagged

This threshold-based approach identifies observations with unusually low likelihood scores relative to the modeled dataset.

---

## 📊 7. Model Evaluation & Results

The model was evaluated using the CIC-IDS-2017 Friday Afternoon DDoS traffic dataset.

### Reported Results

| Evaluation Metric | Result |
|-------------------|--------|
| Model | Custom Gaussian SPN-Inspired Detector |
| Detection Method | Likelihood-Based Anomaly Detection |
| Training Dataset | 70% |
| Testing Dataset | 30% |
| Likelihood Threshold | -32.500935317001556 |
| Reported Accuracy | 98.20% |

### Results Interpretation

The model successfully:

- Estimated statistical distributions from network traffic features.
- Generated likelihood scores for evaluated observations.
- Applied threshold-based anomaly classification.
- Produced a reported accuracy of 98.20%.

### Evaluation Limitations

The lab report describes the evaluation data as containing DDoS attack traffic only.

Consequently:

- The reported accuracy should not be interpreted as validated binary DDoS detection accuracy.
- False-positive performance against benign traffic was not established.
- The threshold requires further calibration using representative normal traffic.
- Additional independent validation is needed before operational deployment.

---

## 🔬 8. Technical Challenges & Solutions

### Challenge 1: Legacy Library Compatibility

**Problem:**

Existing SPN libraries introduced compatibility difficulties within the Windows development environment.

**Solution:**

Implemented a lightweight probabilistic model directly using Python numerical libraries.

### Challenge 2: Invalid Network Traffic Values

**Problem:**

Network flow datasets contained missing and infinite values.

**Solution:**

Applied data cleaning and numerical feature standardization.

### Challenge 3: Numerical Stability

**Problem:**

Combining very small probability densities can introduce numerical instability.

**Solution:**

Used log-likelihood calculations and the log-sum-exp technique.

### Challenge 4: Anomaly Classification

**Problem:**

Likelihood scores require a threshold to distinguish unusual observations from typical patterns.

**Solution:**

Implemented a statistical threshold based on the mean and standard deviation of calculated likelihood scores.

---

## 📂 9. Repository Files

| File | Description |
|------|-------------|
| README.md | Project documentation |
| spn_anomaly_detector.py | Custom probabilistic anomaly detection implementation |
| spn_ids_walkthrough.ipynb | Model development, preprocessing, and evaluation notebook |

---

## 💡 10. Skills Demonstrated

### Network Security

- Network Traffic Analysis
- Intrusion Detection Systems
- Anomaly Detection
- DDoS Traffic Analysis
- Security Analytics

### Machine Learning

- Probabilistic Machine Learning
- Gaussian Probability Distributions
- Sum-Product Network Concepts
- Statistical Thresholding
- Model Evaluation
- Feature Standardization

### Python & Data Analysis

- Python Programming
- NumPy
- Pandas
- SciPy
- Statistical Data Processing
- Custom Algorithm Development

### Security Operations

- Threat Detection Concepts
- Network Anomaly Investigation
- Security Data Analysis
- Intrusion Detection Research
- Detection Model Validation

---

## ✅ 11. Key Project Outcomes

Through this project, I:

- Developed a custom probabilistic network anomaly detection model.
- Processed security traffic data from CIC-IDS-2017.
- Implemented Gaussian-based feature likelihood calculations.
- Applied statistical thresholding to identify unusual network observations.
- Achieved 98.20% reported laboratory accuracy.
- Addressed SPN library compatibility challenges.
- Improved my understanding of probabilistic machine learning for cybersecurity applications.

---

## 🚀 12. Future Improvements

Potential next steps include:

1. Train the anomaly detector using confirmed benign traffic.
2. Evaluate performance against both benign and malicious traffic.
3. Calculate precision, recall, F1-score, and false-positive rates.
4. Compare performance against Random Forest and Isolation Forest.
5. Implement a more expressive SPN architecture using product and sum nodes.
6. Evaluate the system on additional CIC-IDS-2017 traffic captures.
7. Explore integration with Splunk for centralized security monitoring.
8. Investigate real-time network anomaly detection.

---

## 🎓 13. Key Takeaways

This project demonstrates practical experience developing probabilistic anomaly detection techniques for cybersecurity.

By implementing a custom Gaussian-based model, processing network traffic datasets, calculating log-likelihood scores, and evaluating anomaly detection results, I strengthened my understanding of machine learning applications in network security.

The project highlights the potential of probabilistic techniques for supporting intrusion detection research while emphasizing the importance of rigorous model validation.

**Relevant Career Paths:**

- SOC Analyst
- Security Analyst
- Cybersecurity Analyst
- Network Security Analyst
- Security Analytics
- Machine Learning for Cybersecurity

---

## 👨‍💻 Author

**Kingsley Kwakye**

Cybersecurity & Artificial Intelligence Graduate

**Career Focus:** SOC Analyst | Security Analyst | Cybersecurity Analyst

**LinkedIn:** [linkedin.com/in/kingsleykwakye](https://linkedin.com/in/kingsleykwakye)

**GitHub:** [github.com/kingkwakye86-bit](https://github.com/kingkwakye86-bit)

---

**Disclaimer:** This project was completed in a controlled educational environment using the CIC-IDS-2017 cybersecurity dataset. Reported evaluation results represent laboratory findings and should not be interpreted as validated production intrusion detection performance.
