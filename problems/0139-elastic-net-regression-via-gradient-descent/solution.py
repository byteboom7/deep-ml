import numpy as np

def elastic_net_gradient_descent(X, y, alpha1=0.1, alpha2=0.1, learning_rate=0.01, max_iter=1000, tol=1e-4):
    n_samples, n_features = X.shape
    w = np.zeros(n_features)
    b = 0.0
    for _ in range(max_iter):
        # FIX: np.sum(a, b) treats b as an axis, it doesn't add. Use X @ w + b
        y_hat = np.dot(X, w) + b
        error = y_hat - y

        # FIX: np.sum(X) squashes X into one number. Each feature needs its own gradient: X.T @ error
        delta_J_wrt_w = (1/len(X)) * (X.T @ error) + alpha1 * np.sign(w) + 2*alpha2*w
        delta_J_wrt_b = (1/len(X)) * np.sum(error)

        w -= learning_rate * delta_J_wrt_w
        # FIX (missing): the bias was never updated
        b -= learning_rate * delta_J_wrt_b

        # FIX: np.sum can cancel out (+5 and -5 sum to 0) and goes negative, so it "converges" too early
        #      Use the size of the gradient instead
        if np.linalg.norm(delta_J_wrt_w, ord=1) < tol:
            break

    # FIX: return both w and b, and also return when the loop finishes without converging
    return w, b
        