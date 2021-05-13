#https://github.com/nghiaho12/rigid_transform_3D/blob/master/rigid_transform_3D.py
#!/usr/bin/python

import numpy as np

# Input: expects 3xN matrix of points
# Returns R,t
# R = 3x3 rotation matrix
# t = 3x1 column vector

def rigid_transform_3D(A, B):
    assert A.shape == B.shape

    num_rows, num_cols = A.shape
    if num_rows != 3:
        raise Exception(f"matrix A is not 3xN, it is {num_rows}x{num_cols}")

    num_rows, num_cols = B.shape
    if num_rows != 3:
        raise Exception(f"matrix B is not 3xN, it is {num_rows}x{num_cols}")

    # find mean column wise...column mean
    centroid_A = np.mean(A, axis=1)
    centroid_B = np.mean(B, axis=1)

    # Assert centroids are 3x1
    centroid_A = centroid_A.reshape(-1, 1)
    centroid_B = centroid_B.reshape(-1, 1)

    # Mean difference
    Am = A - centroid_A
    Bm = B - centroid_B

    # Calculate Familiar covariance matrix
    H = Am @ np.transpose(Bm)    # np.matmul(A,B.T)

    # # sanity check using rank
    # if linalg.matrix_rank(H) < 3:
    #    raise ValueError("rank of H = {}, expecting 3".format(linalg.matrix_rank(H)))

    # find rotation... Using svd() operator which decomposes the input matrix 
    U, S, Vt = np.linalg.svd(H)   
    R = Vt.T @ U.T

    # special reflection case
    if np.linalg.det(R) < 0:
        print("det(R) < R, reflection detected!, so correcting it ...")
        Vt[2,:] *= -1
        R = Vt.T @ U.T         # Matrixmultiplication

    t = -R @ centroid_A + centroid_B

    return R, t

# Example..Changing camera to Robot Cordinate system
    # 3 points in first frame (Camera) i.e. dataset A
A = np.array([[ 23, 178,100],
              [ 66, 173,100],
              [ 88, 187,100]])

# 3 points in second frame (Robot) i.e. Dataset B
B = np.array([[232, 38,100],
              [208, 32,100],
              [181, 31,100]])

Rot,tra = rigid_transform_3D(A, B)

print("Rotation")
print(Rot)

print("Translation")
print(tra)
