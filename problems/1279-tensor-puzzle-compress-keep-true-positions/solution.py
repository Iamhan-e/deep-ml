import numpy as np

def compress(g: np.ndarray, v: np.ndarray) -> np.ndarray:
    """Pack v[g] into the front of a zero vector of length len(v)."""
    # Your code here
    n= len(g)
    z= []
    for i in range(n):
        
        if g[i]:
            z.append(v[i])
    while len(z) != n:
        z.append(0)
    return np.array(z, dtype=v.dtype)
        
