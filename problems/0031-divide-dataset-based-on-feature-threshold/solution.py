import numpy as np

def divide_on_feature(X, feature_i, threshold):
    # Your code here
    # traverse across the feature dimension and then can select 

    #iterate over a particular dimension 
    mask = X[:, feature_i] >= threshold
    yes = X[mask]
    no = X[~mask]
    return [yes, no]