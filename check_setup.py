import pandas as pd
import numpy as np
import sklearn
import fastapi
import streamlit

print("MachineGuard AI Setup Successful!")

print("Pandas:", pd.__version__)
print("NumPy:", np.__version__)
print("Scikit-learn:", sklearn.__version__)
print("FastAPI:", fastapi.__version__)
print("Streamlit:", streamlit.__version__)

# Load dataset
df = pd.read_csv("dataset/ai4i2020.csv")

print("\nDataset Loaded Successfully!")

print("Dataset Shape:", df.shape)

print("\nFirst 5 Records:")
print(df.head())