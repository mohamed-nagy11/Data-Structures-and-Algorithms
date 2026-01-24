import numpy as np

def split(A):
    n = A.shape[0]
    mid = n // 2
    
    A11 = A[:mid, :mid]
    A12 = A[:mid, mid:]
    A21 = A[mid:, :mid]
    A22 = A[mid:, mid:]
    
    return A11, A12, A21, A22


def combine_matrices(C11, C12, C21, C22):
    row, col = C11.shape
    C = np.zeros((2 * row, 2 * col))
    C[:row, :col] = C11
    C[:row, col:] = C12
    C[row:, :col] = C21
    C[row:, col:] = C22
    
    return C



def strassen(A, B):
    if A.shape[0] != A.shape[1] or B.shape[0] != B.shape[1] or A.shape != B.shape:
        print("Matrices must be square and of the same dimensions")
        return None
    
    n = A.shape[0]
    
    if n == 1:
        return A * B
        
    # split into 4 sub-matrices
    A11, A12, A21, A22 = split(A)
    B11, B12, B21, B22 = split(B)
    
    # Strassen's multiplication
    P = strassen(A11 + A22, B11 + B22)
    Q = strassen(A21 + A22, B11)
    R = strassen(A11, B12 - B22)
    S = strassen(A22, B21 - B11)
    T = strassen(A11 + A12, B22)
    U = strassen(A21 - A11, B11 + B12)
    V = strassen(A12 - A22, B21 + B22)

    C11 = P + S - T + V
    C12 = R + T
    C21 = Q + S
    C22 = P + R - Q + U
    
    C = combine_matrices(C11, C12, C21, C22)
    
    return C
    

# Example usage
A = np.array([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]])
B = np.array([[16, 15, 14, 13], [12, 11, 10, 9], [8, 7, 6, 5], [4, 3, 2, 1]])
C = strassen(A, B)
print("Matrix A:")
print(A)
print("Matrix B:")
print(B)
print("Matrix C:")
print(C)

    