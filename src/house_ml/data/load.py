from pathlib import Path
import pandas as pd
from house_ml.data.download import ensure_dataset_exists


HOUSING_CSV_PATH = Path("datasets/housing/housing/housing.csv")


def load_housing_data() -> pd.DataFrame:
    """
    Load the housing dataset into a pandas DataFrame.

    Returns:
        pd.DataFrame: The housing dataset.
    """

    # Ensure the dataset is downloaded and extracted
    ensure_dataset_exists()

    if not HOUSING_CSV_PATH.exists():
        raise FileNotFoundError(f'''{HOUSING_CSV_PATH} does not exist.
            Please ensure the dataset is downloaded and extracted.''')

    return pd.read_csv(HOUSING_CSV_PATH)



dataset= load_housing_data()
print(dataset.shape)