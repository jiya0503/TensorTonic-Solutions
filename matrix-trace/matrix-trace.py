import numpy as np

def matrix_trace(A: list) -> float:
    """
    Returns the trace as a float.
    """
    A = np.asarray(A)
    sum = 0
    m,n = A.shape
    for i in range(m):
        for j in range(n):
            if i == j:
                sum += A[i][j]
    return float(sum)