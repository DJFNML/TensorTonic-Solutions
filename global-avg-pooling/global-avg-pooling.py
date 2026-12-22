import numpy as np

def global_avg_pool(x: list) -> np.ndarray:
    """
    Returns a spatially averaged NumPy array with shape (C,) or (N, C).
    """
    # Write code here
    x = np.array(x)
    N = C = H = W = 0
    if np.size(x.shape) == 4:
        N, C, H, W = x.shape
        output = np.zeros((N,C))
        for n in range(N):
            for c in range(C):
                output[n, c] = np.mean(x[n, c, :, :])
        return output
    else:
        C, H, W = x.shape
        output = np.zeros(C)
        for c in range(C):
            output[c] = np.mean(x[c, :, :])
        return output
    