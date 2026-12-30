import numpy as np

def one_hot(y: list, num_classes=None) -> np.ndarray:
    """
    Returns a NumPy array with shape (N, K).
    """
    y = np.asarray(y, dtype = int)
    if num_classes == None:
        K = max(y) + 1
    else:
        K = int(num_classes)
    N = len(y)
    result = np.zeros((N , K), dtype=float)
    for i in range(N):
        for j in range(K):
            if(j == y[i]):
                result[i][j] = 1
            else:
                result[i][j] = 0
    return result