import math
import numpy as np

NUM_JOINTS = 7

'''
### dbs = distance from base to shoulder distance_base_shoulder in mm
### dse = distance from shoulder to elbow in mm 
### dew = distance from elbow to wrist in mm 
### dwf = distance from wrist to flange in mm
'''
dbs = 340;
dse = 400;
dew = 400;
dwf = 126;
#DH Params
d = [dbs, 0, dse, 0, dew, 0, dwf]
a = [0, 0, 0, 0, 0, 0, 0]
al = [(-math.pi / 2), (math.pi / 2), (math.pi / 2), (-math.pi / 2), (-math.pi / 2), (math.pi / 2), 0]

def homogenousTMatrix(theta):
    tmatrix = np.eye(4)
    for i in range(len(theta)):
        tmatrix = np.matmul(tmatrix,trMatrix(theta[i],i))
    return tmatrix

def trMatrix (theta,i):
    transformation_m = np.asarray([[math.cos(theta), -(math.sin(theta)*math.cos(al[i])),
                                    math.sin(theta)*math.sin(al[i]), a[i]*math.cos(theta)],
                                   [math.sin(theta), math.cos(theta)*math.cos(al[i]),
                                    -(math.cos(theta)*math.sin(al[i])), a[i]*math.sin(theta)],
                                   [0, math.sin(al[i]), math.cos(al[i]), d[i]],
                                   [0, 0, 0, 1]])
    return transformation_m


def skewSym (vec):
    test = np.array([[0, -vec[2], vec[1]],
                     [vec[2], 0, -vec[0]],
                     [-vec[1], vec[0], 0]])
    return test

def rotZ(angle):
    cg = np.cos(angle)
    sg = np.sin(angle)
    rotZmatrix = np.array([[cg,-sg,0],
                           [sg,cg,0],
                           [0,0,1]],np.float)
    return rotZmatrix

def rotY(angle):
    cb=np.cos(angle)
    sb=np.sin(angle)
    rotY_matrix = np.array([[cb,0,sb],
                  [0,1,0],
                  [-sb,0,cb]],np.float)
    return rotY_matrix

def rotX(angle):
    ca=np.cos(angle)
    sa=np.sin(angle)
    rotXmatrix =np.array([[1,0,0],
                  [0,ca,-sa],
                  [0,sa,ca]],float)
    return rotXmatrix

def euler2rot(euler_angles):

    alpha = euler_angles[0]  # Angle at rotation along x axis
    beta = euler_angles[1]   # Angle at rotation along y axis
    gamma = euler_angles[2]  # Angle at rotation along z axis

    #print (alpha)
    #print(beta)
    #print(gamma)
    # For ZYX - roll pitch yaw
    rot_matrix = np.matmul(np.matmul(rotZ(gamma),rotY(beta)),rotX(alpha))

    return rot_matrix

def rot2euler(rtmatrix):

    alpha = np.arctan2(rtmatrix[2, 1], rtmatrix[2, 2])
    beta = -np.arcsin(rtmatrix[2, 0])
    gamma = np.arctan2(rtmatrix[1, 0], rtmatrix[0, 0])

    euler_angles = np.array([alpha,beta,gamma],np.double)

    return euler_angles

def tr2rot(tmatrix):
    if tmatrix.shape == (4,4):
        return tmatrix[0:3,0:3]
    else:
        print("Shape of the input matrix is {}. It is not a homogeneous matrix. ", tmatrix.shape)


def pos(tmatrix):
    if tmatrix.shape == (4,4):
        return tmatrix[0:3,3]
    else:
        print("Shape of the input matrix is {}. It is not a homogeneous matrix. ", tmatrix.shape)
