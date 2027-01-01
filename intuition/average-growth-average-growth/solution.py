import numpy as np

def average_growth(factors):
    # factors: one per year, e.g. [1.5, 0.5] is +50% then -50%
    # return one yearly factor that stands for all the years


    # x -> f1 -> x1 -> f2 -> x2

    #x -> fans -> x2
    x = 100
    x_init = 100

    factors = np.array(factors)
    for i in factors:
        x =  i * x
    
        print(x_init, i, x)

    # this is for overall growth from current -> final year
    # this is wrong formulea fans = (x - x_init) / 100

    # we need average growth per year 
    fans = (x / x_init) ** (1/ len(factors))
    return fans
    
