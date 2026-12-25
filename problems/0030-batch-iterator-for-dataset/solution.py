import numpy as np

def batch_iterator(X, y=None, batch_size=64):
    # Your code here

    X_new = np.array_split(X, range(batch_size, len(X), batch_size))
    

    if y is None:
        return X_new
    
    y_new = np.array_split(y, range(batch_size, len(y), batch_size))

    return [[x, y] for x, y in (zip(X_new, y_new))]