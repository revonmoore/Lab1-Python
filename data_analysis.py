import pandas as pd

#Load smaple CSV data
df = pd.read_csv("sample.csv")

# Displa basic information
print (df.info())

# Display the first 5 rows of the dataframe
print(df.head())
