import pandas as pd
import numpy as np

def clean_data(input_path, output_path):
    df = pd.read_csv(input_path)

    # Standardize columns
    df.columns = (
        df.columns.str.strip()
        .str.upper()
        .str.replace(" ", "_")
    )

    # Replace -1 with NaN
    df.replace(-1, np.nan, inplace=True)

    id_cols = ['DIST_CODE', 'YEAR', 'STATE_CODE', 'STATE_NAME', 'DIST_NAME']
    numeric_cols = [c for c in df.columns if c not in id_cols]

    df[numeric_cols] = df[numeric_cols].apply(
        pd.to_numeric, errors='coerce'
    ).fillna(0)

    # Remove rows with no cultivation
    area_cols = [c for c in df.columns if 'AREA' in c]
    df = df[df[area_cols].sum(axis=1) > 0]

    df.to_csv(output_path, index=False)
    print(" Cleaned data saved")

if __name__ == "__main__":
    clean_data(
        "data/raw/agriculture_data.csv",
        "data/cleaned/clean_agriculture_data.csv"
    )
