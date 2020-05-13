
import math
import numpy as np

NUM_JOINTS = 7
#DH Params
d = [0.34, 0, 0.40, 0, 0.40, 0, 0.126]
a = [0, 0, 0, 0, 0, 0, 0]
al = [(-math.pi / 2), (math.pi / 2), (math.pi / 2), (-math.pi / 2), (-math.pi / 2), (math.pi / 2), 0]
ori=None

def trMatrix (theta,i):
    transformation_m = np.asarray([[math.cos(theta), -(math.sin(theta)*math.cos(al[i])),
                                    math.sin(theta)*math.sin(al[i]), a[i]*math.cos(theta)],
                                   [math.sin(theta), math.cos(theta)*math.cos(al[i]),
                                    -(math.cos(theta)*math.sin(al[i])), a[i]*math.sin(theta)],
                                   [0, math.sin(al[i]), math.cos(al[i]), d[i]],
                                   [0, 0, 0, 1]], np.float32)
    return transformation_m

def trMatrix(theta):
    tmatrix = np.eye(4)
    for i in range(NUM_JOINTS):
        tmatrix = np.matmul(tmatrix,trMatrix(theta[i],i))
    return tmatrix


def rotZ(angle):
    c = np.cos(angle)
    s = np.sin(angle)
    rotZmatrix = np.array([[c,-s,0],
                  [s,c,0],
                  [0,0,1]])
    return rotZmatrix

def rotY(angle):
    c=np.cos(angle)
    s=np.sin(angle)
    rotYmatrix = np.array([[c,0,s],
                  [0,1,0],
                  [-s,0,c]])
    return rotYmatrix

def rotX(angle):
    c=np.cos(angle)
    s=np.sin(angle)
    rotXmatrix =np.array([[1,0,0],
                  [0,c,-s],
                  [0,s,c]])
    return rotXmatrix

def euler2rot(eulerAngles):

    alpha = eulerAngles[0]  # Angle at rotation along z axis
    beta = eulerAngles[1]   # Angle at rotation along y axis
    gamma = eulerAngles[2]  # Angle at rotation along x axis

    # For ZYX - roll pitch yaw
    rotMatrix = np.matmul(np.matmul(rotZ(alpha),rotY(beta)),rotX(gamma))

    return rotMatrix

def tr2euler(tmatrix):
    alpha = np.arctan2(tmatrix[2, 1], tmatrix[2, 2]);
    beta = -np.arcsin(tmatrix[2, 0]);
    gamma = np.arctan2(tmatrix[1, 0], tmatrix[0, 0]);
    eulerAngles = [alpha,beta,gamma]
    return (eulerAngles)
