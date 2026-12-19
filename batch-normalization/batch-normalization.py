import numpy as np

def batch_norm_forward(x: list, gamma: list, beta: list, eps: float = 1e-5) -> np.ndarray:
    """
    Returns a NumPy array with the same shape as x.
    """
    # Write code here
    x = np.array(x)
    gamma = np.array(gamma)
    beta = np.array(beta)

    axis_red = 0
    if np.size(x.shape) == 4:
        axis_red = (0,2,3)
        gamma = gamma.reshape(1,-1,1,1)
        beta = beta.reshape(1,-1,1,1)

    u = np.mean(x, axis = axis_red, keepdims = True)
    var = np.var(x, axis = axis_red, keepdims = True)

    x_norm = (x - u) / (np.sqrt(var + eps))

    return gamma * x_norm + beta