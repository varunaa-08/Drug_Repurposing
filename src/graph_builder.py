import pandas as pd
import networkx as nx
import os

def load_graph():
    G = nx.Graph()

    # Base directory (important fix)
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    try:
        # -------------------------------
        # LOAD FILES
        # -------------------------------
        dp_path = os.path.join(BASE_DIR, "data", "drug_protein_edges.csv")
        dd_path = os.path.join(BASE_DIR, "data", "drug_disease_edges.csv")
        ddi_path = os.path.join(BASE_DIR, "data", "drug_drug_edges.csv")

        dp = pd.read_csv(dp_path)
        dd = pd.read_csv(dd_path)
        ddi = pd.read_csv(ddi_path)

        print("✅ Files loaded successfully")

        # -------------------------------
        # DRUG - PROTEIN
        # -------------------------------
        for _, row in dp.iterrows():
            drug = str(row.iloc[0])
            protein = str(row.iloc[1])

            G.add_node(drug, node_type="drug")
            G.add_node(protein, node_type="protein")
            G.add_edge(drug, protein, edge_type="targets")

        # -------------------------------
        # DRUG - DISEASE
        # -------------------------------
        for _, row in dd.iterrows():
            drug = f"CTD_DRUG::{row.iloc[0]}"
            disease = f"DISEASE::{row.iloc[1]}"

            G.add_node(drug, node_type="drug")
            G.add_node(disease, node_type="disease")
            G.add_edge(drug, disease, edge_type="treats")

        # -------------------------------
        # DRUG - DRUG
        # -------------------------------
        for _, row in ddi.iterrows():
            d1 = str(row.iloc[0])
            d2 = str(row.iloc[1])

            G.add_node(d1, node_type="drug")
            G.add_node(d2, node_type="drug")
            G.add_edge(d1, d2, edge_type="interacts")

        print(f"✅ Graph created: {len(G.nodes())} nodes, {len(G.edges())} edges")

        return G

    except FileNotFoundError as e:
        print("❌ File not found:", e)
        return None

    except Exception as e:
        print("❌ Error while building graph:", e)
        return None


# -------------------------------
# TEST RUN (optional)
# -------------------------------
if __name__ == "__main__":
    G = load_graph()
    if G:
        print("Sample nodes:", list(G.nodes())[:10])