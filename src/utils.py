import torch

def graph_to_pyg(G):
    node_list = list(G.nodes())
    node2id = {node: i for i, node in enumerate(node_list)}
    id2node = {i: node for node, i in node2id.items()}

    edge_index = []
    for u, v in G.edges():
        edge_index.append([node2id[u], node2id[v]])
        edge_index.append([node2id[v], node2id[u]])

    edge_index = torch.tensor(edge_index, dtype=torch.long).t().contiguous()

    node_types = []
    for node in node_list:
        if "DRUG" in node:
            node_types.append(0)
        elif "PROTEIN" in node:
            node_types.append(1)
        else:
            node_types.append(2)

    x = torch.nn.functional.one_hot(
        torch.tensor(node_types), num_classes=3
    ).float()

    return x, edge_index, node2id, id2node