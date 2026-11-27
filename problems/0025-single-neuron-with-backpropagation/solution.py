import numpy as np

def train_neuron(features: np.ndarray, labels: np.ndarray, initial_weights: np.ndarray, initial_bias: float, learning_rate: float, epochs: int) -> (np.ndarray, float, list[float]):
    weights = initial_weights.copy()
    bias = initial_bias
    mse_values = []

    for _ in range(epochs):
        z = np.dot(features, weights) + bias
        preds = 1 / (1 + np.e ** (-z))

        mse = np.mean((preds - labels) ** 2)
        mse_values.append(mse)

        # TODO: compute gradients for weights and bias
        dMSEbydWj = 2 * np.mean(((preds - labels) * (preds * (1 - preds)))[:, None] * features, axis=0)
        dMSEbydB = 2 * np.mean((preds - labels) * (preds * (1 - preds)))
        # TODO: update weights and bias
        weights -= learning_rate * dMSEbydWj
        bias -= learning_rate * dMSEbydB

    return weights, bias, mse_values
