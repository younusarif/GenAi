import pandas as pd

DataFrame = pd.read_csv(r'F:\Ai & Finance\Artificial Intelligence using Python-Digiskills\Datasets\ecommerce_sales_analytics_5000.csv')
# DataFrame.info()

## Apply Map function to a column
Payment_Type = DataFrame['payment_method'].map(
    {'Card': 'Digital', 
    'Wallet': 'Digital', 
    'COD': 'Cash'}
    ) 

# Verify unique values in the new column
# print(Payment_Type.unique())

# print the Payment_type and payment_method columns side by side to verify the mapping
print(
    pd.DataFrame(
        {'Payment_Type': Payment_Type, 
        'payment_method': DataFrame['payment_method']}
        )
    )



