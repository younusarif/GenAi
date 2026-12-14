import numpy as np
import pandas as pd

# set the maximum number of rows to display to 60
pd.set_option('display.max_rows', None)

from LoanRajat import loan_data
# print(loan_data.head(5))  # Display the first few rows of the DataFrame

# loan_data.info()  

# to_datetime() function is used to convert the 'earliest_cr_line' column to datetime format    
# Convert to datetime format, coercing errors to NaT
loan_data['earliest_cr_line_date'] = pd.to_datetime(
        loan_data['earliest_cr_line'], 
        format='%b-%y', 
        errors='coerce' #If you encounter a value that cannot be converted into a date, don't stop the program. Instead, return NaT
        ) 
print(loan_data[['earliest_cr_line', 'earliest_cr_line_date']])  # Display the original and converted columns   