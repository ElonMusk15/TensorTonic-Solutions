import numpy as np

def swish(x):
    """
    Implement Swish activation function.
    """
    # Write code here
    arr = np.array(x)
    a = 1/(1+np.exp(-arr))
    return arr*a
    pass