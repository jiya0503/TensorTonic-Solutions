import numpy as np

def minmax_scale(X: list, axis: int = 0, eps: float = 1e-12) -> np.ndarray:
    """
    Returns a floating-point NumPy array matching the shape of X.
    """
    x = np.asarray(X, dtype = float)
    min = np.min(x, axis = axis, keepdims = True)
    max = np.max(x, axis = axis, keepdims = True)
    data_range = max-min
    safe_range = np.where(data_range > eps, data_range, 1.0)
    scaled = (x - min)/safe_range
    return np.where(data_range > eps, scaled, 0.0)