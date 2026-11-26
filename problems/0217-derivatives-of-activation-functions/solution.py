def activation_derivatives(x: float) -> dict[str, float]:
    e = 2.718281828459045
    sigmoid = 1 / (1 + e ** (-x))
    tanh = (e**x - e**(-x)) / (e**x + e**(-x))
    return {
        "sigmoid": sigmoid * (1 - sigmoid),
        "tanh": 1 - tanh ** 2,
        "relu": 1.0 if x > 0 else 0.0,
    }