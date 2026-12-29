import torch

def input_gate(h_prev: torch.Tensor, x_t: torch.Tensor,
               W_i: torch.Tensor, b_i: torch.Tensor,
               W_c: torch.Tensor, b_c: torch.Tensor) -> dict:
    """
    Returns a dictionary with input_gate and candidate_state, each with the shape and dtype of h_prev.
    """
    input_gate = torch.sigmoid(torch.matmul(torch.concat((h_prev, x_t), dim = -1), torch.transpose(W_i, 0, 1)) + b_i)
    candidate_state = torch.tanh(torch.matmul(torch.concat((h_prev, x_t), dim = -1), torch.transpose(W_c, 0, 1)) + b_c)
    return {"input_gate": input_gate, "candidate_state": candidate_state}