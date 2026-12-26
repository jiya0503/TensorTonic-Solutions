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
    cmf = (factorial(n)/(factorial(n-k)*factorial(k)))* (p**k)*((1-p)**(n-k))
    sum = 0
    for i in range(k+1):
        sum += (factorial(n)/(factorial(n-i)*factorial(i)))* (p**i)*((1-p)**(n-i))
    return {"pmf" : cmf, "cdf" : sum}