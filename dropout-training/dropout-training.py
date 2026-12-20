import numpy as np

def dropout(
    x: list,
    p: float = 0.5,
    rng: np.random.Generator = None,
) -> tuple[np.ndarray, np.ndarray]:
    """
    Returns (output, dropout_pattern) as NumPy arrays matching the shape of x.
    """
    # Write code here
    x = np.array(x)
    mask = []
    if rng != None:
        mask = rng.random(x.shape)
    else:
        mask = np.random.random(x.shape)
    dropout_pattern = (mask <= 1-p) / (1 - p)
    return (x*dropout_pattern, dropout_pattern)
            
                