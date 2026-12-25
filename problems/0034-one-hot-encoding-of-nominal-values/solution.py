import numpy as np

def to_categorical(x, n_col=None):
    # Your code here
    if n_col is None:
        n_col = np.max(x) + 1

    # we have number of rows (x.shape) , colums (mx)

    ans = np.zeros((len(x), n_col)) 

    for i, val in enumerate(x):
        ans[i][val] = 1
    return ans