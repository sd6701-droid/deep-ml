import numpy as np

def make_diagonal(x):
    # Your code here

    ans = np.zeros((len(x), len(x)))

    ans[np.arange(len(x)), np.arange(len(x))] = x

    return ans 