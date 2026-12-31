# Network Anomaly Detection Using Machine Learning

## Project Overview

This project explores the application of machine learning to network anomaly detection using the UNSW-NB15 cybersecurity dataset.

The objective is to develop and evaluate machine-learning models capable of distinguishing normal network traffic from malicious activity. By analyzing network traffic characteristics, the project investigates how supervised classification and unsupervised anomaly detection can support cybersecurity monitoring.

Five machine-learning algorithms are implemented and compared, with particular emphasis on identifying malicious traffic while considering the operational impact of false-positive alerts.

## Dataset

The project uses the UNSW-NB15 dataset, originally developed by the Australian Centre for Cyber Security (ACCS) at UNSW Canberra.

The dataset contains network traffic records representing normal activity and different categories of cyberattacks.

### Dataset source:

Kaggle: https://www.kaggle.com/datasets/mrwellsdavid/unsw-nb15

Original dataset information: https://research.unsw.edu.au/projects/unsw-nb15-dataset

The Kaggle-hosted version was used because the official UNSW download website was unavailable when the project data was collected.

### Dataset partitions

| Dataset  | Records | Features |
| -------- | ------- | -------- |
| Training | 175,341 | 45       |
| Testing  | 82,332  | 45       |

The original training partition is further divided into:

80% model-training subset

20% validation subset

The original testing partition remains untouched during model development and is reserved for final evaluation.

## Project Objectives

The project aims to:

1. Understand and investigate the UNSW-NB15 network traffic dataset.
2. Perform data preprocessing and exploratory data analysis.
3. Engineer additional network traffic features.
4. Implement and compare supervised and unsupervised machine-learning algorithms.
5. Evaluate model performance using appropriate classification metrics.
6. Apply explainability techniques to investigate model predictions.
7. Examine model limitations, operational subgroup performance, and ethical considerations.
8. Develop a reproducible network anomaly detection workflow.

## Loading exported models

The trained models are saved using Joblib.

The exported pipelines include the custom NetworkFeatureEngineer transformer.

When loading an exported model in a fresh Python process, the NetworkFeatureEngineer class must first be defined or imported using a compatible implementation from the notebook.

For example:

```
import joblib

# Import custom transformer BEFORE loading the model.
from network_feature_engineer import NetworkFeatureEngineer

# Load exported model
model = joblib.load("models/logistic_regression.joblib")
```

## References

- UNSW Canberra, Australian Centre for Cyber Security. UNSW-NB15 Dataset. https://research.unsw.edu.au/projects/unsw-nb15-dataset

- mrwellsdavid. UNSW-NB15 Dataset. Kaggle. https://www.kaggle.com/datasets/mrwellsdavid/unsw-nb15
