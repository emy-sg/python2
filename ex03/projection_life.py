from load_csv import load 

def main():

    left_df = load("income_per_person_gdppercapita_ppp_inflation_adjusted.csv")
    right_df = load("life_expectancy_years.csv")
    print(left_df)
    print("\n\n\n\n\n\n\n")
    print(right_df)

if __name__ == "__main__":
    main()