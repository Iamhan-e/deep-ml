import numpy as np

def triu_ones(n: int) -> np.ndarray:
    """n x n upper-triangular matrix of ones (including diagonal)."""
    # Your code here
    z= np.zeros((n,n))

    for i in range(n):
        z[i, i:]=1
                

    return z