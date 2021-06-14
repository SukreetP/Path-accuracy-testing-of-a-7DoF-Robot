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

#Example
#Robot points
A = np.array([[800.559, -430.056,   339.981],
              [800.559,430.056, 339.923],
              [800.568,-430.041,    339.984],
              [610.023, -499.991,   340.058],
              [608.381, -498.282,   738.768],
              [800.559, 430.056,    339.98]])
 
A =A.T   # Transposed to have each instance as [x,y,z] and not [x1,x2,...xn]  
#Camera points 
B = np.array([[386.523, -349.12,    2086.989],
              [-450.87, -284.62,    2031.087],
              [387.243, -351.53,    2087.195],
              [444.063, -343.04,    2276.608],
              [436.074,  45.092,    2291.748],
              [-453.0,  -292.26,    2031.054]])
B=B.T  # Transposed to have each instance as [x,y,z] and not [x1,x2,...xn]  


 
 
#Function call:
R, t = kabsch(B, A)   # Swapped inorder to get the inversed transfomration instead of just Tcamera_to_robot

print("Rotation:",R.T)
print("Tranlation:",t.T)


print("")
# Tranformation matrix 
transform_cr= np.concatenate((R,t), axis =1)
scalingMatrix = np.array([[0,0,0,1]])
transform_cr = np.concatenate((transform_cr,scalingMatrix),axis = 0)
print("Transformation matrix to be used for evalualtion:")
"""This is the transformation matrix that needs to be multiplied to transforamtion matrix of individual camera log Transformation matrix"""
print(transform_cr)
