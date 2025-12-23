from load_csv import load
import matplotlib.pyplot as plt

def main():
    df = load("file.csv")
    if isinstance(df, None):
        print("Hello")
if __name__ == "__main__":
    main()