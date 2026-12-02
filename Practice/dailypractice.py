import pandas as pd
# set the maximum number of rows to display to 60
pd.set_option('display.max_rows', None)

#importing data from a CSV file
originaldata = pd.read_csv(r'E:\Clouds\Microsoft\Younus\OneDrive - MSFT\Portfolio\DataSets\Maven Toys Data\sales.csv')

#create a deepcopy of the original DataFrame to work with
dirtydata = originaldata.copy(deep=True)  # Create a deep copy of the original DataFrame to work with
print(dirtydata)  # Display the dirty data

