from load_csv import load
import pandas, numpy
import matplotlib.pyplot as plt # type: ignore
from matplotlib.ticker import FuncFormatter, MultipleLocator, MaxNLocator, FixedLocator

def convert(value):
    '''
    # Step 1: Clean the data - convert 'M' to millions and handle missing values
    Step 1: Clean the data - convert 'M' to millions and handle missing values
       Convert "3.28M" to 3.28
       Convert "3.28k" to 3.28/1000
    '''
    if pandas.isna(value):
        return numpy.nan
    elif 'M' in str(value):
        return float(value.replace('M', ''))
    elif 'k' in str(value):
        return float(value.replace('k', '')) / 1000
    else:
        return float(value) / 100000
    

def display(df: pandas.DataFrame):

    try:
        ddf = df.loc[['Belgium', 'France']]
        ddf = ddf.loc[:, '1800':'2050']
        # s2 = df.loc['France']
        # s1.index = pandas.to_numeric(s1.index)
        # s1 = s1.map(convert) #'map' fct is not saving the changes because it returns a new Series
        # s2.index = pandas.to_numeric(s2.index)
        # s2 = s2.map(convert) #'map' fct is not saving the changes because it returns a new Series
        # print(s1, s2)
        # s1.plot(color='blue')
        # s2.plot(color='green')
        # plt.xticks(numpy.arange(1800, 2050, 40))
        # plt.yticks(['20000000', '40000000', '60000000'])
        # plt.yscale(['20M', '40M', '60M'])

        print(type(ddf))
        # dd = ddf.replace('M', '', regex=True)
        # Converts the values inside the DataFrame (the actual data) to numeric types (int or float).
        # df = dd.apply(pd.to_numeric)


        df = ddf.map(convert)

        # Converts the column names of the DataFrame to integers for plotting
        df.columns = df.columns.astype(int)

        ax = df.T.plot() 
        plt.legend(loc="lower right")

        ax.yaxis.set_major_locator(MaxNLocator(nbins=4))  # automatically choose ~6 ticks
        # ax.yaxis.set_major_locator(MultipleLocator(20))  # stupid solution, there is also fixingLocator
        ax.yaxis.set_major_formatter(FuncFormatter(lambda y, _: f"{y:.0f}M"))


        ax.set_xticks(numpy.arange(1800, 2041, 40))

        plt.xlabel('Year')
        plt.ylabel('Population')
        plt.title('Population Projections')
        plt.legend(loc='lower right')
    except Exception as exp:
        print("Error in Displaying fct:", exp)

def main():
    df = load("population_total.csv")
    if df is not None:
        display(df)
    plt.show()
if __name__ == "__main__":
    main()