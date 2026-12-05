import pandas as pd

df = pd.read_csv('Task_1_Retail_EDA/retail_sales_dataset.csv')
print("Shape:", df.shape)
print("\nColumns:\n", df.columns.tolist())
print("\nMissing Values:\n", df.isnull().sum())