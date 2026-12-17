import numpy as np
import pandas as pd

# set the maximum number of rows to display to 60
pd.set_option('display.max_rows', None)

loan_data = pd.read_csv(r'E:\Clouds\Microsoft\Younus\OneDrive - MSFT\Portfolio\Financial Modelling\CreditRiskModeling\Data\loan_data.csv')


def my_practice_commands():
    # Display the first few rows of the DataFrame
    print(loan_data.head(5))  # Display the first few rows of the DataFrame

    # create a deep copy of the DataFrame
    loan_data_copy = loan_data.copy(deep=True)
    print(loan_data_copy.head(5))  # Display the first few rows of the copied DataFrame

    # using the display() function to show the entire DataFrame
    display(loan_data)

    # checking data types of each column in the DataFrame
    print(loan_data.dtypes)  # Display the data types of each column in the Data

    # Display information about the DataFrame, including data types and non-null counts   
    loan_data.info()  

    # unique() method is used to find the unique values in a column of a DataFrame.
    print(loan_data['emp_length'].unique())  # Replace 'column_name' with the actual column name

    #str.replace() method is used to replace a specified substring with another substring in a string column of a DataFrame.
    loan_data['emp_length_cleared'] = loan_data['emp_length'].str.replace('years', '')
    loan_data['emp_length_cleared'] = loan_data['emp_length_cleared'].str.replace('year', '') 
    loan_data['emp_length_cleared'] = loan_data['emp_length_cleared'].str.replace('+', '')
    loan_data['emp_length_cleared'] = loan_data['emp_length_cleared'].str.replace('< 1', '0')
    display(loan_data[['emp_length', 'emp_length_cleared']])  # Display the original and modified columns  

    # Get particlar columns from the DataFrame using indexing
    loan_data[['emp_length']]
    print(loan_data.head(5))  # Display the first few rows of the DataFrame

    # create a deep copy of the DataFrame
    loan_data_copy = loan_data.copy(deep=True)
    print(loan_data_copy.head(5))  # Display the first few rows of the copied DataFrame

    # using the display() function to show the entire DataFrame
    display(loan_data)

    # checking data types of each column in the DataFrame
    print(loan_data.dtypes)  # Display the data types of each column in the Data

    # Display information about the DataFrame, including data types and non-null counts   
    loan_data.info()  

    # unique() method is used to find the unique values in a column of a DataFrame.
    print(loan_data['emp_length'].unique())  # Replace 'column_name' with the actual column name

    #str.replace() method is used to replace a specified substring with another substring in a string column of a DataFrame.
    loan_data['emp_length_cleared'] = loan_data['emp_length'].str.replace('years', '')
    loan_data['emp_length_cleared'] = loan_data['emp_length_cleared'].str.replace('year', '') 
    loan_data['emp_length_cleared'] = loan_data['emp_length_cleared'].str.replace('+', '')
    loan_data['emp_length_cleared'] = loan_data['emp_length_cleared'].str.replace('< 1', '0')
    display(loan_data[['emp_length', 'emp_length_cleared']])  # Display the original and modified columns  

    # Get particlar columns from the DataFrame using indexing
    loan_data[['emp_length']]

    # to_datetime() function is used to convert the 'earliest_cr_line' column to datetime format    
  
    loan_data['earliest_cr_line_date'] = pd.to_datetime(
        # The 'earliest_cr_line' column is being converted to datetime format 
        loan_data['earliest_cr_line'], 

        # The format of the date in the 'earliest_cr_line' column is specified as '%b-%y', 
        # which means that the date is in the format of abbreviated month name followed by a two-digit year 
        # e.g., 'Jan-20' for January 2020).
        format='%b-%y', 
        
        # errors='coerce' will convert any invalid date formats to NaT (Not a Time) instead of raising an error
        errors='coerce'
        ) 
    print(loan_data[['earliest_cr_line', 'earliest_cr_line_date']])  # Display the original and converted columns   

    # create a loop where we iterate through each column in the DataFrame 
    # and print the column name, data type, and number of missing values
    for column in loan_data.columns:
        # f"column: {column}" is a formatted string that will print 
        # the name of the current column being iterated over
        print(f"Column: {column}") 

        # f"loan_data[column].dtype" will print the data type of the current column
        print(f"Data Type: {loan_data[column].dtype}")

        # f"loan_data[column].isnull().sum()" will print the number of 
        # missing values in the current column     
        print(f"Missing Values: {loan_data[column].isnull().sum()}")
        print("-" * 40)  # Print a separator line


    # find dulicate rows in the DataFrame based on all columns
    print(loan_data.duplicated())

    # Find duplicate rows in the DataFrame based on all columns & 
    # store them in a new DataFrame called duplicate_rows
    duplicate_rows = loan_data[loan_data.duplicated()]
    print(duplicate_rows)


    # Remove duplicate rows from the DataFrame &
    # Store the result back in the original DataFrame 
    # using the inplace parameter   
    loan_data.drop_duplicates(inplace=True) 


# Call the function to execute the practice commands 
if __name__ == "__main__":
    my_practice_commands()  

