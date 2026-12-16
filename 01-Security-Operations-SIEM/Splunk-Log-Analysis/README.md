Digital Forensics and Intrusion Detection with Splunk AI Toolkit

Overview

This project demonstrates the use of Splunk Enterprise and the Splunk Machine Learning Toolkit (MLTK) to perform forensic analysis, anomaly detection, and intrusion detection using machine learning techniques. The lab explored classification and regression models and applied them to real-world cybersecurity datasets to identify malicious activity and detect Distributed Denial-of-Service (DDoS) attacks.

Objectives

- Install and configure Splunk Enterprise and the Splunk Machine Learning Toolkit
- Explore machine learning workflows within Splunk
- Perform malware traffic classification
- Predict remote-access activity using regression analysis
- Detect DDoS attacks using network-flow data
- Evaluate model performance using forensic and security analytics techniques

Technologies Used

- Splunk Enterprise
- Splunk Machine Learning Toolkit (MLTK)
- Python for Scientific Computing Add-on
- Pandas
- NumPy
- SciPy
- Scikit-Learn
- CIC IDS 2017 Dataset

Key Activities

Malware Traffic Classification

A Random Forest classification model was trained using firewall traffic data containing approximately 50,000 records. Traffic features such as packet count, byte count, and destination ports were analyzed to predict whether traffic was associated with malicious activity.
Results

- Accuracy: 99%
- Precision: 99%
- Recall: 99%
- F1 Score: 99%

Remote Access Usage Prediction

A Linear Regression model was developed to predict remote-access activity using user behavior and application usage data, including CRM, HR, Webmail, and CloudDrive activity.

Results

- R² Score: 93.72%
- RMSE: 64.13

DDoS Intrusion Detection

Using the CIC IDS 2017 Friday Afternoon DDoS dataset, network traffic records were processed, cleaned, and analyzed. A Random Forest classification model was selected through Splunk Smart Prediction to distinguish benign traffic from DDoS activity.
Results

- Testing Accuracy: 99.95%
- Precision: >99.9%
- Recall: >99.9%
- F1 Score: >99.9%
The confusion matrix demonstrated an extremely low rate of false positives and false negatives, indicating strong detection performance.

Skills Demonstrated

- Security Monitoring
- Threat Detection
- Digital Forensics
- SIEM Operations
- Splunk Enterprise
- Machine Learning for Cybersecurity
- Network Traffic Analysis
- Intrusion Detection
- Log Analysis
- Data Preprocessing
- Security Analytics

Key Takeaways

This project demonstrates how Splunk's Machine Learning Toolkit can be integrated into cybersecurity operations to support malware detection, behavioral analysis, anomaly detection, and network intrusion detection. The lab highlights the value of machine learning in modern Security Operations Centers (SOCs) for improving threat visibility and accelerating security investigations.
