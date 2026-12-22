import numpy as np

def conv2d(x, W, b):
    x = np.array(x)
    W = np.array(W)
    b = np.array(b)

    C_out, C_in, K_H, K_W = W.shape
    N, _ , H, w = x.shape

    output_height = H - K_H + 1
    output_width = w - K_W + 1
    output = np.zeros((N, C_out, output_height, output_width), dtype = float)

    for n in range(N):
        for C in range(C_out): 
            for i in range(output_height):
                for j in range(output_width):
                    window = x[n, :, i: i + K_H, j: j+ K_W]
                    output[n, C, i, j] = (
                        np.sum(window * W[C]) + b[C]
                    )
    return output
        

    