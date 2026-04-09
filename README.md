# Bayesian Network for Diabetes Diagnosis

This project implements a Bayesian Network for predicting diabetes using the Pima Indians dataset.

## Dataset
https://archive.ics.uci.edu/ml/datasets/diabetes

## Features
- Bayesian Network model
- Variable Elimination inference
- Probabilistic prediction

## How to Run
pip install -r requirements.txt
python src/train.py
python src/inference.py

## Results
- Accuracy: 77.9%
- AUC-ROC: 0.847
- Brier Score: 0.168