import torch

def rnn_forward(X: torch.Tensor, h_0: torch.Tensor, W_xh: torch.Tensor,
                W_hh: torch.Tensor, b_h: torch.Tensor) -> dict:
    """
    Returns a dictionary with hidden_states of shape (N, T, H) and final_hidden_state of shape (N, H), both with the dtype of X.
    """
    h_prev = h_0
    hidden_states = torch.zeros((len(X), len(X[0]), h_0.shape[1]), dtype = X.dtype)
    for t in range(1, X.shape[1] + 1):
        x_t = X[:, t-1, :]
        h_t = torch.tanh(torch.matmul(x_t, torch.transpose(W_xh, 0, 1)) + torch.matmul(h_prev, torch.transpose(W_hh, 0, 1)) + b_h)
        hidden_states[:, t-1] = h_t
        h_prev = h_t

    return {"hidden_states": hidden_states, "final_hidden_state": hidden_states[:, -1]}
    