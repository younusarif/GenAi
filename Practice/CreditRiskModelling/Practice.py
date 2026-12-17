import numpy as np
import pandas as pd

# set the maximum number of rows to display to 60
pd.set_option('display.max_rows', None)

from LoanRajat import loan_data
# print(loan_data.head(5))  # Display the first few rows of the DataFrame

# loan_data.info()  

# create a new binary column 'loan_status_binary' based on the 'loan_status' column
loan_data['loan_status_binary'] = loan_data['loan_status'].apply(
    lambda x: 1 if x in ['Charged Off', 'Default', 'Late(31-59 days)', 'Late(60-89 days)'] 
    else 0
    )
print(loan_data[['loan_status', 'loan_status_binary']].head(5))  # Display the first few rows of the DataFrame with the new column


