import numpy as np

def numerical_gradient_check(f, x, analytical_grad, epsilon=1e-7):
    numerical_grad = np.zeros_like(x, dtype=float)
    for i in range(x.size):
        x.flat[i] += epsilon
        fx_plus = f(x)
        x.flat[i] -= 2 * epsilon
        fx_minus = f(x)
        x.flat[i] += epsilon  # Reset
        numerical_grad.flat[i] = (fx_plus - fx_minus) / (2 * epsilon)
        
    denom = np.linalg.norm(analytical_grad) + np.linalg.norm(numerical_grad)
    return numerical_grad, (np.linalg.norm(analytical_grad - numerical_grad) / denom if denom else 0.0)
