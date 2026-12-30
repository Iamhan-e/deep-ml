import numpy as np

def diff(a: np.ndarray) -> np.ndarray:
    """out[0]=a[0]; out[i]=a[i]-a[i-1] for i>0."""
    # Your code here
    if a.size== 0:
        return np.array([], dtype=a.dtype)
    out= np.array([0] * len(a), dtype=a.dtype)
    out[0]= a[0]

    for i in range(1, len(a)):
        out[i]= a[i] - a[i-1]
        
    return out