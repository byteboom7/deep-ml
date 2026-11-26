import math

def single_neuron_model(features: list[list[float]], labels: list[int], weights: list[float], bias: float) -> (list[float], float):
    probs = []
    for feature in features:
        z = sum(f * w for f, w in zip(feature, weights)) + bias
        probs.append(1 / (1 + math.exp(-z)))

    mse = sum((p - y) ** 2 for p, y in zip(probs, labels)) / len(labels)

    probs = [round(p, 4) for p in probs]
    return probs, round(mse, 4)
    
 