import numpy as np
def ordinal_encoding(values: list, ordering: list) -> list:
    """
    Returns the ordinal index of every input value.
    """
    i=0
    dict = {}
    for i,val in enumerate(ordering):
        dict[val] = i
    return [dict[val] for val in values]