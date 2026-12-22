import numpy as np
def maxpool_forward(X: list, pool_size: int, stride: int) -> list:
    """
    Returns the maximum value from every pooling window.
    """
    # Write code here
    X = np.array(X)
    height, width = X.shape
    H_out = int(np.floor((height - pool_size) / stride) + 1)
    W_out = int(np.floor((width - pool_size) / stride) + 1)

    output = []
    for i in range(H_out):
        row = []
        for j in range(W_out):
            window = X[stride * i: stride * i+pool_size, stride * j: stride * j+pool_size]
            row.append(np.max(window))
        output.append(row)

    return output