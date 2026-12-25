import torch
from torch.utils.data import TensorDataset, DataLoader

def batch_iterator(X, y=None, batch_size=64):
    """
    Batch iterator for a dataset represented as PyTorch tensors.

    Args:
        X: Tensor of shape (n_samples, n_features)
        y: Optional Tensor of shape (n_samples,)
        batch_size: Number of samples per batch

    Returns:
        List of Tensor batches (or [X_batch, y_batch] pairs if y is provided)
    """
    # Hint: Use DataLoader with shuffle=False to preserve sample order.

    n = X.shape[0]

    X_new = torch.split(X, batch_size, dim = 0)


    if y is None: 
        return X_new

    y_new = torch.split(y, batch_size, dim = 0)

    
    return [[x, y] for (x, y) in zip(X_new, y_new)]