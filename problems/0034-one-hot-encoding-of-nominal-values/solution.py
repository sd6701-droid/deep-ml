import torch
from typing import Optional
import torch.nn.functional as F

def to_categorical(x: torch.Tensor, n_col: Optional[int] = None) -> torch.Tensor:
    """
    Perform one-hot encoding on a 1D integer tensor `x`. If `n_col` is not provided, infer it from the max value in `x`.
    """
    # Hint: You can use torch.nn.functional.one_hot

    if n_col is None:
        n_col = torch.max(x).item() + 1

    ans = F.one_hot(x.long(), num_classes=n_col)

    return ans
