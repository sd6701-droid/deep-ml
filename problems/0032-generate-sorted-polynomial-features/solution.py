import numpy as np
from itertools import combinations_with_replacement

def polynomial_features(X, degree):
    # ✏️  Your code here
    
    def cal_pol_sort(array):

        features = []
        
        for d in range(degree + 1):
            indx = combinations_with_replacement(range(len(array)), d)
            
            features.extend(np.prod(array[list(j)]) for j in indx)

        return np.sort(features)
            
        
    
    ans = np.array([ cal_pol_sort(i) for i in X])

    return ans