### Inverse Kinematics of LBR iiwa7 R800
import math,cmath
import numpy as np
from numpy.core._multiarray_umath import ndarray

from src import transformations as tf
import csv
'''Input: theta_2 or theta_4 or theta_6
   Output: GCK, either 1 or -1
'''

#TODO : S & T configurations


# modified for testing test_inverse_kinematics.py
def global_coordinate(g):
    return g


class InverseKinematics:
    # Creates constructor for class object
    def __init__(self,x,y,z, a,b,c,gc,psi):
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
        set_of_config = np.array(
            [["X", "Y", "Z", "Alpha", "Beta", "Gamma", "PSI", "A1", "A2", "A3", "A4", "A5", "A6", "A7"]])
        GC2 = global_coordinate(self.gc[0])
        GC4 = global_coordinate(self.gc[1])
        GC6 = global_coordinate(self.gc[2])

        #print("GC parameters :  \n",GC2, GC4, GC6)
        #print(self.theta)

        # p07 is the position coordinates x,y,z as column vector
        p07 = np.array([[self.x], [self.y], [self.z]])
        #print("p07:\n", p07)

        ###r07 is the rotation matrix from euler angles a,b,c
        r07 = tf.euler2rot([self.a, self.b, self.c])
        #print("r07 Euler Rotation:\n", r07)

        #t0_7 = tf.homogeneousTMatrix(self.theta)

        #r07 = tf.tr2rot(t0_7)
        #print("r07 :\n", r07)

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
        #print("p26:", p26)

        v_Th = tf.virtualAngles(p26, GC4)
        #print('Virtual Angles:', v_Th * 180 / math.pi)
        virtual_theta = v_Th.tolist()
        #print(virtual_theta)
        #print(type(virtual_theta))

        #PSI = [0, 90 * math.pi / 180, -90 * math.pi / 180]

        As, Bs, Cs, Aw, Bw, Cw = tf.auxillaryM(virtual_theta, p26, r07)
        #tf.limitSingularities(As, Bs, Cs, Aw, Bw, Cw, GC2, GC6)

        # Modified for testing test_inverse_kinematics.py
        #print("PSI = ", math.degrees(self.psi))
        # modified for testing test_inverse_kinematics.py
        #joint_angles = tf.jointAngles(v_Th, As, Bs, Cs, Aw, Bw, Cw,self.psi * math.pi / 180, GC2, GC6)

        # Configurations are generated for PSI values of -pi to pi
        for PSI in range(-180, 180, 1):
            joint_angles = tf.jointAngles(v_Th, As, Bs, Cs, Aw, Bw, Cw, PSI * math.pi / 180, GC2, GC6)
            if joint_angles is None:
                configuration = "No solution exists within the limits"
            else:
                #configuration = [round(math.degrees(joint_angles[0]),4), round(math.degrees(joint_angles[1]),4), round(math.degrees(joint_angles[2]),4), round(math.degrees(joint_angles[3]),4), round(math.degrees(joint_angles[4]),4),round(math.degrees(joint_angles[5]),4), round(math.degrees(joint_angles[6]),4)]
                configuration = [round((joint_angles[0]),4), round((joint_angles[1]), 4),
                                 round((joint_angles[2]), 4), round((joint_angles[3]), 4),
                                 round((joint_angles[4]), 4), round((joint_angles[5]), 4),
                                 round((joint_angles[6]), 4)]
                current_config = np.concatenate((np.array((self.x, self.y, self.z, self.a, self.b, self.c, PSI)), configuration))
                set_of_config = np.vstack((set_of_config, current_config))
        #print(set_of_config)
        return set_of_config[1:]