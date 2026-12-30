import pandas as pd

# Create two sample DataFrames
CustomerData = pd.DataFrame({
    'CustomerID': [1, 2, 3, 4],
    'CustomerName': ['Alice', 'Bob', 'Charlie', 'David']
})  

OrderData = pd.DataFrame({
    'OrderID': [101, 102, 103, 104],
    'CustomerID': [1, 2, 2, 3],
    'OrderAmount': [250, 150, 300, 200]
})  

# Merge the two DataFrames on 'CustomerID'
inner_merge = pd.merge(CustomerData, OrderData, on='CustomerID', how='inner')
print("Inner Merge Result:")
print(inner_merge)  

#concat rows
concatenated_df = pd.concat([CustomerData, OrderData], axis=0, ignore_index=True)
print("\nConcatenated DataFrame:")
print(concatenated_df)
