import pandas as pd

def clean_dataset(df: pd.DataFrame) -> pd.DataFrame:
    """Apply the cleaning rules to the raw diabetes dataset."""
    # Remove invalid gender and discharges that don't allow a normal readmission
    exclude_codes = [9, 11, 12, 13, 14, 19, 20, 21]
    df_clean = df[
        (df["gender"] != "Unknown/Invalid")
        & ~df["discharge_disposition_id"].isin(exclude_codes)
    ].copy()

    # weight: ~97% missing; payer_code: insurance type, specific to the US
    df_clean = df_clean.drop(columns=["weight", "payer_code"])

    # Fill remaining missing values
    missing_cols = ["medical_specialty", "race", "diag_1", "diag_2", "diag_3"]
    df_clean[missing_cols] = df_clean[missing_cols].fillna("Unknown")

    # Merge codes that all mean "unknown"
    unknown_codes = {
        "admission_type_id": [5, 6, 8],
        "discharge_disposition_id": [18, 25, 26],
        "admission_source_id": [9, 15, 17, 20, 21],
    }
    for column, codes in unknown_codes.items():
        df_clean[column] = df_clean[column].astype(str).replace(
            {str(code): "Unknown" for code in codes}
        )

    # Drop constant columns
    constant_cols = [c for c in df_clean.columns if df_clean[c].nunique(dropna=False) == 1]
    df_clean = df_clean.drop(columns=constant_cols)

    # Create target variable
    df_clean["readmitted_30d"] = (df_clean["readmitted"] == "<30").astype(int)
    df_clean = df_clean.drop(columns=["readmitted"])

    return df_clean

if __name__ == "__main__":
    df = pd.read_csv("data/raw/diabetic_data.csv",
                     na_values="?", keep_default_na=False, low_memory=False)
    clean_dataset(df).to_csv("data/processed/diabetes_clean.csv", index=False)