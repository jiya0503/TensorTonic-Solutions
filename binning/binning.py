def binning(values: list, num_bins: int) -> list:
    """
    Returns the equal-width bin index of every value.
    """
    max_val = max(values)
    min_val = min(values)
    w = (max_val-min_val)/num_bins
    bin = []
    if min_val == max_val:
        return [0] * len(values)
    for val in range(len(values)):
        bin.append(min(int((values[val]-min_val)/w), num_bins-1))
    return bin