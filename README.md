# Bayesian Network for Diabetes Diagnosis

## Overview

This project implements a Bayesian Network model to predict diabetes using the Pima Indians Diabetes dataset.

## Dataset

https://archive.ics.uci.edu/ml/datasets/diabetes

## Model Structure

* Age → BMI, Glucose
* BMI → BloodPressure, Diabetes
* Glucose → Insulin, Diabetes
* Pedigree → Diabetes

## Features

* Probabilistic prediction using Bayesian Networks
* Exact inference using Variable Elimination
* Data preprocessing with discretization

## How to Run

pip install -r requirements.txt
python src/train.py
python src/inference.py

## Output Example

Probability distribution of Diabetes given evidence.

## Results

* Accuracy: ~77.9%
* AUC-ROC: ~0.847

## Author

Aryan Thummar
