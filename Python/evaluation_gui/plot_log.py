import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import plotly.express as px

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
    H = Am @ np.transpose(Bm)  # np.matmul(A,B.T)

    # find rotation...Using svd() operator which decomposes H
    U, S, Vt = np.linalg.svd(H)
    R = Vt.T @ U.T
    # Trnslation
    t = -R @ centroid_A + centroid_B

    return R, t


# Example
# Robot
A = np.array([[800.559, -430.056, 339.981],
              [800.559, 430.056, 339.923],
              [800.568, -430.041, 339.984],
              [610.023, -499.991, 340.058],
              [608.381, -498.282, 738.768],
              [800.559, 430.056, 339.98]])

A = A.T
# Camera
B = np.array([[386.523, -349.12, 2086.989],
              [-450.87, -284.62, 2031.087],
              [387.243, -351.53, 2087.195],
              [444.063, -343.04, 2276.608],
              [436.074, 45.092, 2291.748],
              [-453.0, -292.26, 2031.054]])
B = B.T

# Function call:
R, t = kabsch(B, A)  # Swapped inorder to get the Tsystem inverse

transform_cr = np.concatenate((R, t), axis=1)
scalingMatrix = np.array([[0, 0, 0, 1]])
transform_cr = np.concatenate((transform_cr, scalingMatrix), axis=0)

filename = '/mnt/c/Users/Metallica/Downloads/Sensor_data/Sensor_data/cartesian_1.csv'
new = []
df = pd.read_csv(filename, skiprows=6, usecols=["X.1", "Y.1", "Z.1"]).dropna()
sensor_cartesian_array = np.array([df["X.1"].array.to_numpy()*100, df["Y.1"].array.to_numpy()*100, df["Z.1"].array.to_numpy()*100])
for a in sensor_cartesian_array.transpose():
    a = np.append(a, 1)
    frame = np.dot(transform_cr, a.T)
    new.append(frame)
ufo = pd.DataFrame(new, columns=['X', 'Y', 'Z', 'Scaling'])
ufo['CS'] = 'sensor_in_rcs'
print(ufo)
# ufo.to_csv("sensor_to_robot_arm_angle_1.csv")

filename = '/mnt/c/Users/Metallica/Downloads/CartesianTest_4.csv'
df = pd.read_csv(filename, skiprows=6, usecols=["X.1", "Y.1", "Z.1"])
