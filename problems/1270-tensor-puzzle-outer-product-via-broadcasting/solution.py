import numpy as np

def outer(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Outer product of 1-D arrays a and b via broadcasting."""
    # Your code here
    res= []
    for i in range(len(a)):
        ro= []
        for j in range(len(b)):
            
            ro.append( a[i] * b[j])
        res.append(ro)

    return res
