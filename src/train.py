import pandas as pd
from pgmpy.estimators import MaximumLikelihoodEstimator
from model import create_model

data = pd.read_csv('data/diabetes.csv')

data.rename(columns={
    'DiabetesPedigreeFunction': 'Pedigree',
    'Outcome': 'Diabetes'
}, inplace=True)

# Discretization
data['Glucose'] = pd.cut(data['Glucose'], bins=3, labels=[0,1,2])
data['BMI'] = pd.cut(data['BMI'], bins=3, labels=[0,1,2])
data['Age'] = pd.cut(data['Age'], bins=3, labels=[0,1,2])
data['BloodPressure'] = pd.cut(data['BloodPressure'], bins=3, labels=[0,1,2])
data['Insulin'] = pd.cut(data['Insulin'], bins=3, labels=[0,1,2])
data['Pedigree'] = pd.cut(data['Pedigree'], bins=2, labels=[0,1])

data = data.astype(int)

model = create_model()
model.fit(data, estimator=MaximumLikelihoodEstimator)

print("Model trained successfully")