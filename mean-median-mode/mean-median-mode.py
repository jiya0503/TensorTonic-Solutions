from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    x = np.asarray(x, dtype = float)
    sum = 0
    for i in range(len(x)):
        sum += x[i]
    mean = float(sum/len(x))
    ordered = sorted(x)
    middle = len(x) // 2
    if len(x) % 2 == 1:
        median = ordered[middle]
    else:
        median = (ordered[middle-1] + ordered[middle])/2
    mode = ordered[0]
    run_count = 0
    best_count = 0
    for i in range(len(x)):
        if (i>0) and (ordered[i] == ordered[i-1]):
            run_count += 1
        else:
            run_count = 1
        if run_count > best_count:
            best_count = run_count
            mode = ordered[i]
    return {"mean" : mean, "median" : float(median), "mode" : float(mode)}