# -*- coding: utf-8 -*-

import numpy as np

def kabsch(A, B):
    """B is aligned to A"""
    assert A.shape == B.shape

    num_rows, num_cols = A.shape
    
    # find mean column wise
    centroid_A = np.mean(A, axis=1)
    centroid_B = np.mean(B, axis=1)

    # ensure centroids are 3x1
    centroid_A = centroid_A.reshape(-1, 1)
    centroid_B = centroid_B.reshape(-1, 1)

    # subtract mean
    Am = A - centroid_A
    Bm = B - centroid_B
   # # Calculate Familiar covariance matrix
    H = Am @ np.transpose(Bm)   # np.matmul(A,B.T)

    # find rotation...Using svd() operator which decomposes H 
    U, S, Vt = np.linalg.svd(H)
    R = Vt.T @ U.T
   #Trnslation
    t = -R @ centroid_A + centroid_B

    return R, t

#################################################################################################################################################################################################33    
# TESTING WITH SYNTHETIC DATA  
#from registration import registration

# Randomized rotation and translation
R = np.random.rand(3,3)
t = np.random.rand(3,1)

# Create Gaussian function as noise 
mu, sigma = 0, 0.1 
noise_rot = np.random.normal(mu, sigma, [3,3])
noise_tra = np.random.normal(mu, sigma, [3,1])

# Adding noise to rotation and translation
Noisy_rotation= R + noise_rot
Noisy_translation = t +noise_tra


# make R a proper rotation matrix, force orthonormal
U, S, Vt = np.linalg.svd(R)
R = U@Vt

A = np.random.rand(3, 6)  # 6points
B = R@A + t

# Recover R and t
ret_R, ret_t = kabsch(A, B)

# Compare the recovered R and t with the original
B2 = (ret_R@A) + ret_t

# Find the root mean squared error
err = B2 - B
err = err * err
err = np.sum(err)
rmse = np.sqrt(err/6)   # n = 6

# print("Points A:")
# print(A.T)
# print("")

# print("Points B")
# print(B.T)
# print("")

print("Ground truth rotation:\n",R.T);
print("-----")

print("Recovered rotation:\n",ret_R.T)

print("-----")

print("Ground truth translation:\n",t.T)
print("-----")

print("Recovered translation:\n",ret_t.T)
print("-----")

print("RMSE:\n", rmse)
