import numpy as np

def r_squared(y_true, y_pred):
    average = np.mean(y_true)
    SSR = np.sum((y_true - y_pred) ** 2)
    SST = np.sum((y_true - average) ** 2)
    return 1 - SSR / SST