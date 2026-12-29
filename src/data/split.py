import pandas as pd
from sklearn.model_selection import StratifiedGroupKFold

def split_dataset(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Split into train and test, keeping each patient in only one set."""
    splitter = StratifiedGroupKFold(n_splits=5, shuffle=True, random_state=42)
    train_idx, test_idx = next(
        splitter.split(df, df["readmitted_30d"], groups=df["patient_nbr"]) # we want that the same patient does not go to both sets
    ) # the next will get the first arrangment of the 5 possible splits, we can use any of them since they are all random and stratified
    return df.iloc[train_idx], df.iloc[test_idx]

if __name__ == "__main__":
    df = pd.read_csv("data/processed/diabetes_clean.csv",
                     keep_default_na=False, low_memory=False)
    train, test = split_dataset(df)

    shared = set(train["patient_nbr"]) & set(test["patient_nbr"])
    assert not shared, "Há doentes no treino e no teste"

    for name, part in [("train", train), ("test", test)]:
        print(name, part.shape, round(part["readmitted_30d"].mean(), 4))
        part.to_csv(f"data/processed/{name}.csv", index=False)