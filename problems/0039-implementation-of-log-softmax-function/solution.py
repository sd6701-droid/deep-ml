import numpy as np

def log_softmax(scores: np.ndarray) -> np.ndarray:
    # Your code here
    
    ans = scores - np.log(np.sum(np.exp(scores)))
    return ans 