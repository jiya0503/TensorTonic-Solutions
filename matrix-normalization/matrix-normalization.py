import numpy as np

def matrix_normalization(matrix: list, axis=None, norm_type: str = "l2") -> np.ndarray:
    """
    Returns a NumPy array with the same shape as matrix.
    """
    # Write code here
    # dtype=float is just for safety
    ORD = {'l1':1,"l2":2,"max": np.inf}
    
    a = np.array(matrix, dtype=float)

    norms = np.linalg.vector_norm(a,ord=ORD[norm_type], axis=axis, keepdims=True)
    return a / np.where(norms == 0, 1.0, norms)

    
        