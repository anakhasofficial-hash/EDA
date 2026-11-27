import pandas as pd

# pd.Series(data)

data = [1,2,3,4,5,6,7]

result = pd.Series(data)

print(result)

# list/tuple/dictionary - one-dimention data

# creating series using a dictionary

data = {"a":10,"b":20,"c":30,"d":40,"e":50,"f":60,"g":70}

print(pd.Series(data))

result = pd.Series(data)

# key becomes the index of the series and the values becomes the data

# Atributes
# -------

print(result.ndim)  # to check the dimention
print(result.shape)
#column
#ndim
#shape
#loc  -  loc[rows_condition,columns_selection]  - for condition
#iloc - for position

# if u have multiple condition u have to give parnthesis

data = pd.read_csv("sample (1).csv")
df = pd.DataFrame(data)

# methods
# ------
df.head()  #to select first item
df.tail()  # to select last item
df.describe()
df.info()      #returns overall methods from dataframe 
df.groupby()

# selecting a specific column from the dataframe

df["age"]  # returning a single column as series
df[["first_name","job"]]  # returning the two columns as a dataframe
df[["age"]] # return one column as a dataframe

# deleting a column from the database
df.drop(columns=["age"])  # return the df without the column age temporarly
df.drop(columns= ["age"],inplace= True) # it will wipe out age column permanently
# or
# df = df.drop(columns=["age"]) # the column age remove from df permanently

# In pandas 'and' is represent as '&'
# 'or' represnt as '|'

# to select a column and row
# --------------------------

# column - label
# row - index

df[0:5] # row slicing get the row of elements from index 0 to 4
df["age"] # column selection >> selecting a full column

df.head()  #to select first item
df.tail()  # to select last item

# aggregate function
# ------------------

# sum(),count(),max(),min(),mean(),size()

# count() do not count the missing values from the dataset but size() will

# .sort_values                       (default = ascending order)
# . sort_values(ascending = false)   (for descending order)