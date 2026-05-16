import pandas as pd
from config import DATA_PATH

def load_ctd():
    return pd.read_csv(
        DATA_PATH + "CTD_chemicals_diseases.csv",
        sep="\t",
        comment="#",
        low_memory=False
    )

def load_drug_protein():
    return pd.read_csv(DATA_PATH + "drug_protein_edges.csv")

def load_ddi():
    return pd.read_csv(DATA_PATH + "drug_drug_edges.csv")