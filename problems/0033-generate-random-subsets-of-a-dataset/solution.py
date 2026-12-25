import numpy as np

def get_random_subsets(X, y, n_subsets, replacements=True):
    # Your code here

    X = np.array(X)
    y = np.array(y)
    ans = []
    n = len(X)
    for i in range(n_subsets):
        if replacements:
           idx = np.random.choice(n, n, replace=replacements)
        else:
           idx = np.random.choice(n,  n//2, replace=replacements)
        X_subset = list(X[idx])
        y_subset = list(y[idx])
        ans.append((X_subset, y_subset))

    return ans 
    