import numpy as np

def rmse(y_true, y_pred):
    y_true = np.array(y_true)
    y_pred = np.array(y_pred)
    if y_true.size == 0 or y_true.shape != y_pred.shape:
        raise ValueError("Inputs must be non-empty and the same shape")
    return round(float(np.sqrt(np.mean((y_true - y_pred) ** 2))), 3)