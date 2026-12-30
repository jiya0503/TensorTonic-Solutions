import numpy as np

def robust_scaling(values: list) -> list:
    """
    Returns values centered by the median and scaled by the interquartile range.
    """
    x_scaled = []
    sorted_val = sorted(values)
    Q2 = np.median(sorted_val)
    if(len(values)%2==1):
        n1 = sorted_val[:(len(values)//2)]
        n3 = sorted_val[(len(values)//2)+1:]
    else:
        n1 = sorted_val[:(len(values)//2)]
        n3 = sorted_val[(len(values)//2):]
    Q1 = np.median(n1)
    Q3 = np.median(n3)
    for val in values:
        if len(n1) == 0 or (Q3-Q1) == 0:
            x_scaled.append(val-Q2)
        else:
            x_scaled.append((val - Q2)/(Q3-Q1))
    return x_scaled