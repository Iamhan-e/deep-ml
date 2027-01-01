import numpy as np

def cumsum(a: np.ndarray) -> np.ndarray:
    """Inclusive cumulative sum of 1-D array a without np.cumsum."""
    # Your code here
    n= len(a)
    low_matrix= np.tri(n,n)

    m= low_matrix * a
    return m.sum(axis=1)
