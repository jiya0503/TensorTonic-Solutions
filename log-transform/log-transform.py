import math

def log_transform(values: list) -> list:
    """
    Returns the log1p-transformed values. Rounding to four decimals is optional.
    """
    values = np.asarray(values)
    ans =[]
    for v in values:
        ans.append(round(float(math.log1p(v)),4))
    return ans