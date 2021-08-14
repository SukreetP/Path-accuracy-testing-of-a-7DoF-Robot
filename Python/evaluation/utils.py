import np
import math
from scipy.spatial.distance import euclidean


def rotation_matrix(alpha,beta,gamma):
    '''Reads CSV file with alpha,beta and gamma in degrees
       Returns: Rotation matrix for each row'''

    # Rotation matrix

    r11 = math.cos(beta) * math.cos(gamma)
    r12 = math.sin(alpha) * math.sin(beta) * math.cos(gamma) - math.cos(alpha) * math.sin(gamma)
    r13 = math.cos(alpha) * math.sin(beta) * math.cos(gamma) + math.sin(alpha) * math.sin(gamma)
    r21 = math.cos(beta) * math.sin(gamma)
    r22 = math.sin(alpha) * math.sin(beta) * math.sin(gamma) + math.cos(alpha) * math.cos(gamma)
    r23 = math.cos(alpha) * math.sin(beta) * math.sin(gamma) - math.sin(alpha) * math.cos(gamma)
    r31 = -math.sin(beta)
    r32 = math.sin(alpha) * math.cos(beta)
    r33 = math.cos(alpha) * math.cos(beta)
    rot_matrix = np.array([[r11, r12, r13],
                           [r21, r22, r23],
                           [r31, r32, r33]])
    # print(rotation_matrix)

    return rot_matrix;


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


Robot = np.array([[681.74, 299.9, 340.2],
                  [691.68, 0.1, 340.1],
                  [711.15, 92.1, 322.5],
                  [710.08, 112.0, 321.3]])

camera = np.array([[-365.76, -183.4, 1793.0],
                   [-64.84, -184.0, 1807.4],
                   [-160.58, -201.6, 1782.9],
                   [-184.58, -203.0, 1783.0]])

Robot_27_july = np.array([[800.558, -430.072, 339.912],
                          [745.74, -395.114, 655.863],
                          [745.664, 395.071, 656.111],
                          [800.558, 430.074, 339.938],
                          [800.558, -430.058, 339.927],
                          [800.558, 430.058, 339.937],
                          [610.025, 499.957, 340.087]])

Camera_27_july = np.array([[371.3945, -186.47035, 1722.7867],
                           [335.41, 129.6443, 1783.6678],
                           [-456.9870, 133.9374, 1739.39948],
                           [-489.2797, -181.6156, 1674.9054],
                           [371.3724, -186.4581, 1722.7609],
                           [-489.2590, -181.6287, 1674.8781],
                           [-570.411255, -184.858383, 1861.761841]])

A = Robot_27_july.T
B = Camera_27_july.T

# Function call:
R, t = kabsch(B, A)  # Swapped inorder to get the Tsystem inverse

# Tranformation matrix
transform_cr = np.concatenate((R, t), axis=1)
scalingMatrix = np.array([[0, 0, 0, 1]])

transform_cr = np.concatenate((transform_cr, scalingMatrix), axis=0)


def frechet_distance(P, Q):
    p_length = len(P)
    q_length = len(Q)

    # Filling and replicating matrix
    distance_matrix = np.ones((p_length, q_length)) * -1

    # fill the first value with the distance between
    # the first two points in P and Q
    distance_matrix[0, 0] = euclidean(P[0], Q[0])

    # load the first column and first row with distances (memorize)
    for i in range(1, p_length):
        distance_matrix[i, 0] = max(distance_matrix[i - 1, 0], euclidean(P[i], Q[0]))

    for j in range(1, q_length):
        distance_matrix[0, j] = max(distance_matrix[0, j - 1], euclidean(P[0], Q[j]))

    for i in range(1, p_length):
        for j in range(1, q_length):
            distance_matrix[i, j] = max(
                min(distance_matrix[i - 1, j], distance_matrix[i, j - 1], distance_matrix[i - 1, j - 1]),
                euclidean(P[i], Q[j]))

    # print("Frechet distance: ", distance_matrix[p_length-1, q_length-1])
    return distance_matrix[p_length - 1, q_length - 1]


def orientation_error(R):
    '''Input: R = Rrobot.T *  Rcamera'''
    t = np.trace(R)
    a = (t - 1) / 2
    theta = math.acos(a)
    return np.rad2deg(theta)

def rotY(angle):
    cb=np.cos(angle)
    sb=np.sin(angle)
    rotY_matrix = np.array([[cb,0,sb],
                  [0,1,0],
                  [-sb,0,cb]],np.float)
    return rotY_matrix