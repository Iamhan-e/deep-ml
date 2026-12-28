import numpy as np

def diag(A: np.ndarray) -> np.ndarray:
    """Return the main diagonal of square matrix A."""
    # Your code here
    dia= []

    for i in range(len(A)):
        dia.append(A[i][i])
    
    return dia
