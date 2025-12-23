from load_csv import load
import pandas # type: ignore
import numpy # type: ignore
import matplotlib.pyplot as plt # type: ignore

# Matplotlib provides extensive options for controlling axis scales and limits:
#  plt. (for pyplot interface)  , and   ax.  (for object-oriented axes interface)

# 

def display(df: pandas.DataFrame):
    '''
    Return Serie and since loc is row oriented so, it the first argument is row name
    ser = df['1800']
    ser = df[['France']]
    -----------------------------------------------------
    # using .loc[[]] #####
    df.loc['row1']  # returns a Series (the data types are the columns A, B, etc.)
    df.loc[['row1']] # returns a DataFrame (a table with one row)
    -----------------------------------------------------
    df.loc[:, 'A']	Selects all rows (:), returns column 'A' as a Series.	pandas.Series
    df.loc[:, ['A']]	Selects all rows (:), returns column 'A' as a DataFrame.   
    '''
    try:
        s = df.loc['France']
        # print(type(s))
        # print(s.index.dtype)
        s.index = pandas.to_numeric(s.index)
        # print(s.index.dtype)
        s.plot()
        plt.xticks(numpy.arange(1800, 2080 + 1, 40))
        plt.xlabel('Year')
        plt.ylabel('Life expentancy')
        plt.title('France Life expectancy Projections')
        plt.title("France Life expectancy Projections")

    except Exception as exp:
        print("Error in display fct:", exp)

def main():
    df = load("file.csv")
    # print(df)
    # if not isinstance(df, None):
    if df is not None:
        display(df)
    plt.show()
if __name__ == "__main__":
    main()