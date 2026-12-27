import numpy as np
def ordinal_encoding(values: list, ordering: list) -> list:
    """
    Returns the ordinal index of every input value.
    """
    ordering = np.asarray(ordering)
    values = np.asarray(values)
    i=0
    dict = {}
    for val in ordering:
        dict[val] = i
        i+=1
    ans = []
    for j in values:
        ans.append(dict[j])
    return ans