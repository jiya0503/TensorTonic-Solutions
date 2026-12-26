import math

def factorial(n:int):
    result = 1
    for i in range(1, n+1):
        result *= i
    return result
def binomial_pmf_cdf(n: int, p: float, k: int) -> dict:
    """
    Returns a dictionary with pmf and cdf.
    """
    pmf = math.comb(n, k) * p**k * (1-p)**(n-k)
    cdf = 0
    for i in range(0,k+1):
        cdf += math.comb(n, i) * p**i * (1-p)**(n-i)
    return {"pmf" : float(pmf), "cdf" : float(cdf)}