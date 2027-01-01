import math

def rolling_std(values: list, window_size: int) -> list:
    """
    Returns the population standard deviation of every complete window.
    """
    n = len(values)
    k = window_size
    nyu = []
    std = []
    udp = n-k+1

    for i in range(udp):
        sum = 0
        for j in range(k):
                sum += values[(i) + j]
        nyu.append(sum/k)    
    for i in range(udp):
        sum_1 = 0
        for j in range(k):
                sum_1 += ((values[(i) + j]) - nyu[i])**2
        std.append(math.sqrt(sum_1/k))
    return std