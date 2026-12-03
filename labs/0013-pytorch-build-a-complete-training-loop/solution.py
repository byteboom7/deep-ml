# --- cell 1 ---
import torch
import torch.nn as nn
import torch.optim as optim
import torch.nn.functional as F

def train_model(model, X_train, y_train, X_val, y_val, epochs, batch_size, lr):
    history = []
    optimizer = optim.Adam(model.parameters(), lr=lr)
    criterion = nn.CrossEntropyLoss()
    n = len(X_train)

    for epoch in range(1, epochs + 1):
        model.train()
        perm = torch.randperm(n)
        total_loss = 0.0

        for i in range(0, n, batch_size):
            idx = perm[i:i + batch_size]
            X_batch, y_batch = X_train[idx], y_train[idx]

            optimizer.zero_grad()
            outputs = model(X_batch)
            loss = criterion(outputs, y_batch)
            loss.backward()
            optimizer.step()

            total_loss += loss.item() * len(idx)

        avg_loss = total_loss / n

        model.eval()
        with torch.no_grad():
            outputs = model(X_val)
            val_loss = criterion(outputs, y_val).item()
            predictions = outputs.argmax(dim=1)
            correct = (predictions == y_val).sum().item()
            val_accuracy = correct / len(y_val)

        history.append({
            'epoch': epoch,
            'train_loss': avg_loss,
            'val_loss': val_loss,
            'val_accuracy': val_accuracy,
        })

    return history