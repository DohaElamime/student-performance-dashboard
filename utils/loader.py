import pandas as pd


def load_data(path="data/students.csv"):
    """
    Charge le fichier CSV.
    """
    df = pd.read_csv(path)
    return df