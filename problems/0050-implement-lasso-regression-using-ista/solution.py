import numpy as np

def soft_threshold(w: np.ndarray, threshold: float) -> np.ndarray:
    return np.sign(w) * np.maximum(np.abs(w) - threshold, 0)

def l1_regularization_gradient_descent(X: np.ndarray, y: np.ndarray, alpha: float = 0.1, learning_rate: float = 0.01, max_iter: int = 1000, tol: float = 1e-4) -> tuple:
    n_samples, n_features = X.shape
    weights = np.zeros(n_features)
    bias = 0.0

    for _ in range(max_iter):
        # FIX: compute the error once, before anything updates, and include + bias in the predictions
        error = np.dot(X, weights) + bias - y

        w_temp = weights - learning_rate * (1/len(X)) * (np.transpose(X) @ error)

        # FIX: 'threshold' doesn't exist here, so use learning_rate * alpha
        # FIX: store the result in new_weights; writing to 'w' left 'weights' at zero forever
        new_weights = np.sign(w_temp) * np.maximum(np.abs(w_temp) - learning_rate * alpha, 0)

        # FIX: 'b' was never defined, so update 'bias' itself
        # FIX: step size is learning_rate, not threshold
        bias = bias - learning_rate * (1/len(X)) * np.sum(error)

        # FIX (missing): stop once the weights barely change, using tol
        if np.max(np.abs(new_weights - weights)) < tol:
            weights = new_weights
            break
        weights = new_weights

    # FIX: 'pass' returned None, so return the result
    return weights, bias
