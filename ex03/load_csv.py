import pandas as pd
from pandas import DataFrame

# The pandas.read_csv() function primarily returns a pandas.DataFrame object. However, under specific conditions,
# it can return a pandas.io.parsers.TextFileReader object.
# To determine the type of object returned by read_csv(), you can use the type() function
# print(type(...))   return (type(data)) # <class 'pandas.core.frame.DataFrame'>
# also can use "isinstance()" to check if is DataFrame

# You can access the "dtype" attribute of a NumPy array to inspect its data type
# In essence, "data_type.dtype" or "data_type.dtypes"
# "dtype" is for homogeneous data structures like Series and NumPy arrays, 
# while "dtypes" is for heterogeneous structures like DataFrames, allowing you to inspect the data type of each individual column.

# data_type.ndim: Directly returns the number of dimension (attribute)
# data_type.shape: Returns a Tuple indicating the size of each dimension (attribute)
# len(data_type): For a single list or tuple, returns the size of the first dimension

# set_index() method in Pandas is used to set the index of the DataFrame
# ===> Once set, the specified column will become the new row labels of the DataFrame

# df.set_index('column_name)
# By default, the pandas ".set_index()" method returns a New DataFrame with the specified index
# leaving the original DataFrame Unchanged.
# ===> the only way to modify the original DataFrame is you add the parameter: "inplace=True"

def load(path: str) -> DataFrame:
    '''
        The function takes a path as argument, and:
            Display the dimensions of the dataSet and returns it
    '''
    try:
        data = pd.read_csv(path)
        # print(data.ndim)
        print("Loading dataset of dimensions", data.shape) # size(height*width), form, ...
        # print("Type:", type(data))
        # print(data.dtypes)
        # df = data.set_index('country')
        # return (df)
        data.set_index('country', inplace=True)
        return(data)
    except FileNotFoundError:
        print(f"Error: The file '{path}' was not found.")
        return None
    except pd.errors.EmptyDataError:
        print(f"Error: The file '{path}' is empty.")
        return None
    except pd.errors.ParserError as e:
        print(f"Error parsing CSV file '{path}': {e}")
        return None
    except Exception as e:
        print(f"An unexpected error occurred while reading '{path}': {e}")
        return None
