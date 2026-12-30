import numpy as np

def ridge_loss(X: np.ndarray, w: np.ndarray, y_true: np.ndarray, alpha: float) -> float:
    # Your code here

    n, d = X.shape
    
    mse = np.sum([(y - x.T @ w) ** 2  for x, y in zip(X, y_true)]) / n

    ans = mse + alpha * np.sum([ i * i for i in w])


    return ans 
