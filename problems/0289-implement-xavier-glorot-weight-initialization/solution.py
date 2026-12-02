import numpy as np

def xavier_initialization(shape: tuple, mode: str = 'uniform', seed: int = None) -> np.ndarray:
    if seed is not None:
        np.random.seed(seed)

    if mode == "uniform":
        limit = (6/(shape[0]+shape[1]))**(0.5)
        return np.random.uniform(-limit, limit, shape)
    elif mode == "normal":
        sigma = (2/(shape[0]+shape[1]))**(0.5)
        return np.random.normal(0, sigma, shape)
    else:
        raise ValueError

    