### Inverse Kinematics of LBR iiwa7 R800
import math,cmath
import numpy as np
from numpy import linalg as la
from src import transformations as tf
from sklearn import preprocessing

'''Input: theta_2 or theta_4 or theta_6
   Output: GCK, either 1 or -1
'''

# modified for testing test_inverse_kinematics.py
def global_coordinate(theta,g):
    return g

class InverseKinematics:
    # Creates constructor for class object
    def __init__(self, x,y,z, a,b,c,gc, theta,psi):
        self.theta = theta
        self.x = x
        self.y = y
        self.z = z
        self.a = a
        self.b = b
        self.c = c
        # modified for testing test_inverse_kinematics.py
        self.gc = gc
        self.psi = psi

    def inverseKinematics(self):
        # modified for testing test_inverse_kinematics.py
        GC2 = global_coordinate(self.theta[1], self.gc[0])
        GC4 = global_coordinate(self.theta[3], self.gc[1])
        GC6 = global_coordinate(self.theta[5], self.gc[2])
        print(GC2, GC4, GC6)
        print(self.theta)
        ### p07 is the position coordinates x,y,z as column vector
        p07 = np.array([[self.x], [self.y], [self.z]])
        print("p07:\n", p07)

        ###r07 is the rotation matrix from euler angles a,b,c
        r07 = tf.euler2rot([self.a, self.b, self.c])
        print("r07 Euler Rotation:\n", r07)

        t0_7 = tf.homogeneousTMatrix(self.theta)

        r07 = tf.tr2rot(t0_7)
        print("r07 :\n", r07)

        ###Parameter to compute inverse kinematics
        base = np.array([[0, 0, tf.dbs]])
        shoulder = np.array([[0, tf.dew, 0]])
        elbow = np.array([[0, 0, tf.dse]])
        wrist = np.array([[0, 0, tf.dwf]])

        # Taking transpose to make it column vector
        p02 = base.T
        p24 = shoulder.T
        p46 = elbow.T
        p67 = wrist.T

        # Equation 3
        p26 = np.asarray(p07 - p02 - np.matmul(r07, p67))
        print("p26:", p26)

        v_Th = tf.virtualAngles(p26, self.theta[0], GC4)
        print('Virtual Angles:', v_Th * 180 / math.pi)
        virtual_theta = v_Th.tolist()
        print(virtual_theta)
        print(type(virtual_theta))

        #PSI = [0, 90 * math.pi / 180, -90 * math.pi / 180]

        As, Bs, Cs, Aw, Bw, Cw = tf.auxillaryM(virtual_theta, p26, r07)
        tf.limitSingularities(As, Bs, Cs, Aw, Bw, Cw, GC2, GC6)
        # modified for testing test_inverse_kinematics.py
        print("PSI = ", self.psi)
        # modified for testing test_inverse_kinematics.py
        joint_angles = tf.jointAngles(v_Th, As, Bs, Cs, Aw, Bw, Cw,self.psi * math.pi / 180, GC2, GC6)

        # for PSI in range(-180, 180, 1):
        # print("PSI = ", PSI)
        # configuration = tf.jointAngles(v_Th, As, Bs, Cs, Aw, Bw, Cw, PSI * math.pi / 180, GC2, GC6)
        # return configuration

        if joint_angles is None:
            configuration = "No solution exists within the limits"
        else:
            configuration = [round(math.degrees(joint_angles[0]),4), round(math.degrees(joint_angles[1]),4), round(math.degrees(joint_angles[2]),4), round(math.degrees(joint_angles[3]),4), round(math.degrees(joint_angles[4]),4),round(math.degrees(joint_angles[5]),4), round(math.degrees(joint_angles[6]),4)]
        print(configuration)
        return configuration










