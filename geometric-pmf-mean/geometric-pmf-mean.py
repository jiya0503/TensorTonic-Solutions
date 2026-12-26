import numpy as np

def geometric_pmf_mean(k: list, p: float) -> dict:
    """
    Returns a dictionary with pmf and mean.
    """
    k = np.asarray(k,dtype = float)
    pmf = []
    for i in k:
        pmf.append(((1-p)**(i-1))*p)
        mean = 1/p
    return {"pmf" : pmf, "mean" : mean }