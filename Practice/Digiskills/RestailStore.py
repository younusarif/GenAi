import pandas as pd
import numpy as np

Raw_data = pd.read_csv(
    r"F:\Ai & Finance\Artificial Intelligence using Python-Digiskills\Datasets\retail_sales.csv",
    parse_dates=["Date"],
    dtype={
        "Category": "category",
        }
)

# print(Raw_data)

# Convert the 'Profit' column to numeric, coercing errors to NaN    
# Raw_data['Profit'] = pd.to_numeric(Raw_data['Profit'], errors='coerce')    

# Convert required columns to categorical data type
# Raw_data['Region'] = Raw_data['Region'].astype('category')

# Raw_data.info()

# Print memory usage and data types of the DataFrame
# print("Memory usage of the DataFrame:")
# print(Raw_data.memory_usage(deep=True))

# Check for missing values in the DataFrame
# print(Raw_data.isna().sum())

# fill missing values in the 'Quantity' column with the mode of the column
# mode zero is used to fill missing values in the 'Quantity' column with the most frequently occurring value (mode) of that column. 
# This is a common technique for handling missing data, especially when the mode is a reasonable estimate for the missing values.
Raw_data['Quantity'] = Raw_data['Quantity'].fillna(Raw_data['Quantity'].mode()[0]) 

# print only quantity column
# print(Raw_data['Quantity'])

# fill missing values in the 'Sales' column with the median of the column
Raw_data['Sales'] = Raw_data['Sales'].fillna(Raw_data['Sales'].median())

# fill missing values in the 'Category' column with the mode of the column
Raw_data['Category'] = Raw_data['Category'].fillna(Raw_data['Category'].mode()[0])

# Drop rows with missing values in the 'Region' column
Raw_data = Raw_data.dropna(subset=['Region'])
# Raw_data.info()

# print(Raw_data['Category'])

# convert to lowercase
Raw_data['Category_Clean'] = Raw_data['Category'].str.lower()

# Print the original and cleaned category columns
print(Raw_data[['Category', 'Category_Clean']])

#Replace - with space in the 'Category_Clean' column
Raw_data['Category_Clean'] = Raw_data['Category_Clean'].str.replace('-', ' ')

#sort  the dataframe by quantity in descending order
Quantity_sorted = Raw_data.sort_values(by='Quantity', ascending=True)
Sales_sorted = Raw_data.sort_values(by='Sales', ascending=True)

# update raw data with sorted data
Raw_data = Quantity_sorted
Raw_data = Sales_sorted

print(Raw_data[['Quantity', 'Sales']])

# Rank salary within age groups
Raw_data['Quantity_Rank'] = Raw_data.groupby(
    'Category_Clean')['Quantity'].rank(
        method='dense', ascending=False)

# Print the original and ranked quantity columns
print(Raw_data[['Category_Clean', 'Quantity', 'Quantity_Rank']])    
