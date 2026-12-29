import torch

def update_gate(h_prev: torch.Tensor, x_t: torch.Tensor,
                W_z: torch.Tensor, b_z: torch.Tensor) -> torch.Tensor:
    """
    Returns the update-gate values with the shape and dtype of h_prev.
    """
    return torch.sigmoid(torch.matmul(torch.concat((h_prev, x_t), dim = -1), torch.transpose(W_z, 0, 1)) + b_z)
