
import math
import numpy as np

NUM_JOINTS = 7
#DH Params
d = [0.34, 0, 0.40, 0, 0.40, 0, 0.126]
a = [0, 0, 0, 0, 0, 0, 0]
al = [(-math.pi / 2), (math.pi / 2), (math.pi / 2), (-math.pi / 2), (-math.pi / 2), (math.pi / 2), 0]

def tMatrix (theta,i):
    m_transformation = np.asarray([[math.cos(theta), -(math.sin(theta)*math.cos(al[i])),
                                    math.sin(theta)*math.sin(al[i]), a[i]*math.cos(theta)],
                                   [math.sin(theta), math.cos(theta)*math.cos(al[i]),
                                    -(math.cos(theta)*math.sin(al[i])), a[i]*math.sin(theta)],
                                   [0, math.sin(al[i]), math.cos(al[i]), d[i]],
                                   [0, 0, 0, 1]], np.float32)
    return m_transformation

def tMatrix(theta):
    M = np.eye(4)
    for i in range(NUM_JOINTS):
        M = np.matmul(M,tMatrix(theta[i],i))
    return M