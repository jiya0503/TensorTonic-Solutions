import math 
def winsorize(values: list, lower_pct: float, upper_pct: float) -> list:
    """
    Returns values clipped to the interpolated percentile bounds.
    """
    a = sorted(values)
    def percentile(p):
        k = ((len(values) - 1) * p) / 100
        lower = math.floor(k)
        upper = math.ceil(k)

        return a[lower] + (k - lower)*(a[upper]-a[lower])

    lower_bound = percentile(lower_pct)
    upper_bound = percentile(upper_pct)

    result = []

    for x in values:
        if x < lower_bound:
            result.append(lower_bound)
        elif x > upper_bound:
            result.append(upper_bound)
        else:
            result.append(x)

    return result