import pandas as pd
df = pd.read_csv("matches.csv")

#How Big is the Data
print(df.shape)

#How does the data look like
print(df.sample(5))

#What is the data type of columns
print(df.info())

#Are there any missing values
print(df.isnull().sum())

#How does the data look mathematically
print(df.describe())

#Any duplicate values?
print(df.duplicated().sum())

#correlation btn columns
print(df.corr(numeric_only=True))