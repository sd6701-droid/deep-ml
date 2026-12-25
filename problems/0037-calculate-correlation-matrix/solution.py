import numpy as np

def calculate_correlation_matrix(X, Y=None):
    # Your code here
    X = np.array(X)
    if Y is None:
        Y = X
    else:
        Y = np.array(Y)

    ans = np.zeros((X.shape[1], Y.shape[1]))
    
    def cov(ar1, ar2):
        return np.sum((ar1 - np.mean(ar1)) * (ar2 - np.mean(ar2))) / (len(ar1) - 1)

    def std(ar):
        # calculate std:
        return np.sqrt(np.sum( (ar - np.mean(ar)) ** 2) / (len(ar) - 1)) 


    for i in range(X.shape[1]):
        for j in range(Y.shape[1]):
            ans[i][j] = cov(X[:, i], Y[:, j]) / (std(X[:, i]) * std(Y[: ,j]))
        
    return ans