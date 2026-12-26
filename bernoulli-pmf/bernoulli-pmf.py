import numpy as np

def bernoulli_pmf_and_moments(x: list, p: float) -> dict:
    """
    Returns a dictionary with pmf, mean, and variance.
    """
    mean = p
    variance = p * (1-p)
    pmf = []
    x = np.asarray(x, dtype = float)
    for i in range(len(x)):
        if x[i] == 0:
            pmf.append(1-p)
        else:
            pmf.append(p)
    return {"pmf" : pmf, "mean" : mean, "variance" : variance}