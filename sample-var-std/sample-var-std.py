import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    x = np.asarray(x, dtype = float)
    n = len(x)
    sum = 0
    for i in range(n):
        sum += x[i]
    mean = float(sum/n)
    sum_1 = 0
    for i in x:
        sum_1 += (i - mean)**2
    variance = float(sum_1/(n-1))
    return {"variance" : variance , "standard_deviation" : np.sqrt(variance)}
    pass