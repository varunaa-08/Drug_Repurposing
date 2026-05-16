import torch
import torch.nn as nn

def train(model, predictor, data, optimizer):
    model.train()
    predictor.train()

    optimizer.zero_grad()

    z = model(data.x, data.edge_index)
    pred = predictor(z, data.edge_label_index)

    loss = nn.BCELoss()(pred, data.edge_label.float())

    loss.backward()
    optimizer.step()

    return loss.item()