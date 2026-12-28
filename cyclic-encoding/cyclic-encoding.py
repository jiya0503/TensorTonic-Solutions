import math

def cyclic_encoding(values: list, period: float) -> list:
    """
    Returns the sine and cosine encoding of every cyclic value.
    """
    output = []
    for v in values:
        theeta = (2* (math.pi)*v)/ period
        sin = math.sin(theeta)
        cosine = math.cos(theeta)
        output.append([sin,cosine])
    return output                               
    