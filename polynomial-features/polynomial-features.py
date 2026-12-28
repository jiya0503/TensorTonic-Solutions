def polynomial_features(values: list, degree: int) -> list:
    """
    Returns powers from zero through degree for every value.
    """
    out = []
    
    for i in values:
        row = []
        for d in range(degree +1):
            row.append(i ** d)
        out.append(row)
    return out
    
        