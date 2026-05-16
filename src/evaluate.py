def print_predictions(z, predictor, test_data, id2node):
    scores = predictor(z, test_data.edge_label_index)

    for i in range(10):
        src = id2node[test_data.edge_label_index[0][i].item()]
        dst = id2node[test_data.edge_label_index[1][i].item()]
        print(f"{src} ↔ {dst} → {scores[i].item():.4f}")