import pandas as pd
# set the maximum number of rows to display to unlimited
pd.set_option('display.max_rows', 60)

# create a dataseries
data_series = pd.Series([1, 2, 3, 4, 5])
print(data_series) # print the dataseries
# display = data_series # display the dataseries

#series vs dataframe
dataframe = pd.DataFrame({'column1': [1, 2, 3], 'column2': [4, 5, 6]})
# display = dataframe # display the dataframe
print(dataframe) # print the dataframe
