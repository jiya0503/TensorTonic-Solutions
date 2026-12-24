import numpy as np
import math

def euclidean_distance(x: list, y: list) -> float:
    """
    Returns the Euclidean distance as a Python float.
    """
    x = np.asarray(x, dtype = float)
    y = np.asarray(y, dtype = float)
    diff = 0.0
    sum = 0.0
    for i in range(len(x)):
        diff = x[i] - y[i]
        sum += diff * diff
    return math.sqrt(sum)