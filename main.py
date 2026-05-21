import pandas as pd
import seaborn as sns


def main():
    # Load a built-in dataset from seaborn
    df = sns.load_dataset("penguins")

    print("=== Penguins Dataset ===")
    print(f"Shape: {df.shape}")
    print(f"\nColumns: {list(df.columns)}")
    print(f"\nSpecies counts:\n{df['species'].value_counts()}")
    print(f"\nNumeric summary:\n{df.describe()}")


if __name__ == "__main__":
    main()
