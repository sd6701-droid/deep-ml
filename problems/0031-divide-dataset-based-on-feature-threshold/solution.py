import numpy as np

def divide_on_feature(X, feature_i, threshold):
    # Your code here
    # traverse across the feature dimension and then can select 


    yes = [ i  for i in X if i[feature_i] >= threshold]
    no =  [ i  for i in X if i[feature_i] < threshold]
    return [yes, no]