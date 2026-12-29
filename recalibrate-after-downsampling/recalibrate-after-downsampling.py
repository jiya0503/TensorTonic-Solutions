import numpy as np

def recalibrate_after_downsampling(p: list, negative_keep_rate: float) -> np.ndarray:
    """
    Returns the corrected probabilities for a model trained after keeping     only a fraction of the negatives.
    """
    q =[]
    for val in p:
        q.append(val/(val + ((1-val)/negative_keep_rate)))
    return q
