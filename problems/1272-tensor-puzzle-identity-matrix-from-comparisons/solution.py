import numpy as np

def eye(n: int) -> np.ndarray:
    """n x n identity matrix without np.eye."""
    # Your code here
    zeros= np.zeros((n, n))

    for i in range(n):
        zeros[i][i]= 1

    return zeros

