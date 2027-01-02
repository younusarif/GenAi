from pathlib import Path
import pandas as pd

# to get the path of the csv file
filepath = (
    Path(r"F:\Ai & Finance")
    / "Artificial Intelligence using Python-Digiskills"
    / "Datasets"
    / "ecommerce_sales_analytics_5000.csv"
)
# to read the csv file and create a dataframe
RawDataFrame = pd.read_csv(filepath)

# to get the information about the dataframe
# RawDataFrame.info() 

# Create the mapped series and add it directly as a new column
RawDataFrame['Payment_Type'] = RawDataFrame['payment_method'].map(
    {'Card': 'Digital', 
    'Wallet': 'Digital', 
    'COD': 'Cash'}
    ) 

# Verify unique values in the new column
print(RawDataFrame['Payment_Type'].unique())

#count the total digital and cash payment types
payment_type_counts = RawDataFrame['Payment_Type'].value_counts()
# print(payment_type_counts) 


# print the Payment_type and payment_method columns side by side to verify the mapping
print(
    pd.DataFrame(
        {'Payment_Type': RawDataFrame['Payment_Type'], 
        'payment_method': RawDataFrame['payment_method']}
        )
    )
# using size and groupby to get the number of payment types
payment_type_counts = RawDataFrame.groupby("Payment_Type").size()
print(payment_type_counts)

# using apply to create a new column based on conditions
def revenue_category(row): # name of new column is revenue_category
    if row['revenue'] > 500:
        return 'High'
    elif row['revenue'] >= 200:
        return 'Medium'
    else:
        return 'Low'    
print(DataFrame.apply(revenue_category, axis=1)) # axis=1 means apply the function to each row

# using count function to count the number of rows in each revenue category 
DataFrame['revenue_category'].value_counts()
print(DataFrame['revenue_category'].value_counts())

# Count the number of rows in each revenue category
revenue_category_counts = DataFrame.apply(revenue_category, axis=1).value_counts()
print(revenue_category_counts)
