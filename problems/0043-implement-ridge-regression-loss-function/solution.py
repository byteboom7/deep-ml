import numpy as np

def ridge_loss(X: np.ndarray, w: np.ndarray, y_true: np.ndarray, alpha: float) -> float:
    L = (1/len(X))*(np.sum((y_true - np.dot(X, w))**2)) + alpha * np.sum(w**2)
    return L
    
