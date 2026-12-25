import pandas as pd
import numpy as np

Raw_data = pd.read_csv(
    r"F:\Ai & Finance\Artificial Intelligence using Python-Digiskills\Datasets\retail_sales.csv",
    parse_dates=["Date"],
    dtype={
        "Category": "category",
        }
)

# Convert the 'Profit' column to numeric, coercing errors to NaN    
Raw_data['Profit'] = pd.to_numeric(Raw_data['Profit'], errors='coerce')    

# Convert required columns to categorical data type
Raw_data['Region'] = Raw_data['Region'].astype('category')

Raw_data.info()

# Print memory usage and data types of the DataFrame
print("Memory usage of the DataFrame:")
print(Raw_data.memory_usage(deep=True))

