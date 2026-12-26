import math
def fact(x):
    result =1
    for i in range(1,x+1):
        result*= i
    return result
def poisson_pmf_cdf(lam: float, k: int) -> dict:
    """
    Returns a dictionary with pmf and cdf.
    """
    pmf = (math.exp(-lam) * (lam ** k))/ fact(k)
    cdf =0
    for i in range(k+1):
        cdf+=(math.exp(-lam) * (lam ** i))/ fact(i)
    return {"pmf" : pmf, "cdf" : cdf}