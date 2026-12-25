import numpy as np

def shuffle_data(X, y, seed=None):
    # Your code here

    if seed is  not None: 
        np.random.seed(seed)
    n = X.shape[0] 
    new_perm = np.random.permutation(n)
        
    X_new = [X[i] for i in new_perm]
    y_new = [y[i] for i in new_perm]



    return X_new, y_new