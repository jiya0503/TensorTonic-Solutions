import numpy as np

def time_based_split(timestamps: list, train_end: int, gap: int, val_end: int) -> dict:
    """
    Returns a dictionary with train_idx and val_idx as sorted integer NumPy arrays.
    """
    train = []
    validation = []
    for val in range(len(timestamps)):
        if timestamps[val]<train_end:
            train.append(val)
        elif train_end <= timestamps[val] < (train_end + gap):
            pass
        elif train_end + gap <= timestamps[val] < val_end:
            validation.append(val)
        else:
            pass
    train.sort()
    validation.sort()
    return {"train_idx": train , "val_idx" : validation}       
