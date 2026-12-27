import numpy as np
def frequency_encoding(values: list) -> list:
    """
    Returns the relative frequency of every input value.
    """
    count = 0
    values = np.asarray(values)
    values_1 = sorted(values)
    output = {}
    for i,key in enumerate(values_1):
        if i>0 and values_1[i] == values_1[i-1]:
            count+=1
        else:
            count = 1
        if i == len(values_1)-1 or values_1[i] != values_1[i+1]:
            output[key] = count/len(values)
    return [output[val] for val in values]