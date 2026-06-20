import pandas as pd
import os

folder = "data/raw"

for file in os.listdir(folder):

    if file.endswith(".csv"):

        print("="*60)
        print("FILE:", file)

        df = pd.read_csv(os.path.join(folder,file))

        print("SHAPE")
        print(df.shape)

        print("\nDTYPES")
        print(df.dtypes)

        print("\nHEAD")
        print(df.head())
        
        print("\nNull values:")
        print(df.isnull().sum())

        print("\nDuplicates:")
        print(df.duplicated().sum())


        print("\nColumns:")
        print(df.columns)

        print("\nDescription:")
        print(df.describe())

        
        