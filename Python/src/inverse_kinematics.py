### Inverse Kinematics of LBR iiwa7 R800
import math
import numpy as np
from numpy import linalg as la
from src import transformations as tf
from sklearn import preprocessing

GC4 =1

def virtualAngles(p26):
    p26_norm = la.norm(p26)
    p26_norm_squared = p26_norm * p26_norm
    print("p26_norm :", p26_norm)

    ### Function to calculate joint angle 4_virtual
    theta_4_virtual = GC4*(np.arccos(p26_norm_squared-(tf.dse*tf.dse) - (tf.dew*tf.dew)/(2*tf.dew*tf.dse)))
    theta_4_virtual_degrees = math.degrees(theta_4_virtual)
    print("Joint angle 4 virtual in degrees")
    print(theta_4_virtual_degrees)

    ###  theta_3_virtual is zero because shoulder-elbow vector and wrist-elbow vector are aligned in the same xy-plane.
    theta_3_virtual = 0
    print("Joint 3 virtual")
    print(theta_3_virtual)

    r01_zplane = [[0],[0],[1]]
    print("Rotation matrix R01,z:")
    print(r01_zplane)

    p26_cross_r01_zplane = np.cross(p26.flatten(),r01_zplane.flatten())  # no need to flatten as both are 1-D column vector of same dimension
    p26_cross_R01_zplane_norm = LA.norm(p26_cross_r01_zplane)
    print(p26_cross_R01_zplane_norm)

    # x and y component of p26
    p26_xplane = p26[0]
    p26_yplane = p26[1]

    if (p26_cross_R01_zplane_norm > 0):
        theta_1_virtual = np.arctan2(p26_yplane, p26_xplane)
    elif (p26_cross_R01_zplane_norm == 0):
        theta_1_virtual = 0
    print("theta_1_virtual")
    print(theta_1_virtual)

    ###Equation 6 :Calculation of Θ_2_v and Φ- angle formed between the shoulder-wrist vector(P26)and the shoulder-elbow vector(P24)

    angle_phi = np.arccos(((tf.dse * tf.dse) + p26_norm_squared - (
                tf.dew * tf.dse)) / (2 * tf.dse * p26_norm))
    print('Angle phi')
    print(angle_phi)

    ### Equation 7:
    ### Function to calculate the angle between shoulder-wrist vector P26 and shoulder-elbow vector P24
    p26_xplane = float(p26[0])
    p26_yplane = float(p26[1])
    p26_zplane = float(p26[2])

    p26_xplane_squared = p26_xplane ** 2
    p26_yplane_squared = p26_yplane ** 2

    sum_of_squares_of_p26_xplane_and_p26_yplane = p26_xplane_squared + p26_yplane_squared
    sqrt_sum_of_squares_of_p26_xplane_and_p26_yplane = math.sqrt(sum_of_squares_of_p26_xplane_and_p26_yplane)

    first_term = np.arctan2(sqrt_sum_of_squares_of_p26_xplane_and_p26_yplane, p26_zplane)
    second_term = GC4*angle_phi
    theta_2_virtual = first_term + second_term
    print('theta_2_virtual')
    print(theta_2_virtual)

    virtualTheta = [theta_1_virtual,theta_2_virtual,theta_3_virtual,theta_4_virtual]
    return virtualTheta

def compute_as_bs_cs (virtualTheta,p26):
    # In order to calculate Equation (14) we need following parameters
    p26_unit = preprocessing.normalize(p26.T, norm='l1')
    print(p26_unit)
    p26_skew = tf.skewSym(p26_unit)

    PSI = 0 * math.pi / 180
    # Rodrigues Rotation Formula
    R0_PSI = np.eye(3)+(np.sin(PSI))*p26_skew+(1-np.cos(PSI))*np.matmul(p26_skew,p26_skew)
    print("R0_PSI")
    print(R0_PSI)

    tv03 = tf.homogenousMatrix(virtualTheta[0:2])
    print("Tv03 \n",tv03)
    rv03 = tf.tr2rot(tv03)
    print("Rv03 \n",rv03)

    As = np.matmul(p26_skew, rv03)
    Bs = np.matmul(-(np.matmul(p26_skew,p26_skew)), rv03)
    Cs = np.matmul(np.matmul(p26_skew,p26_skew.T), rv03)

    print(As)
    print(Bs)
    print(Cs)

    return As,Bs,Cs

def inverseKinematics(x,y,z,a,b,c):

    ### p07 is the position coordinates x,y,z as column vector
    p07=np.array([[x],[y],[z]])
    print("p07:\n",p07)

    ###r07 is the rotation matrix from euler angles a,b,c
    r07 = tf.euler2rot([a,b,c])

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

    #Equation 3
    p26=p07-p02-(r07.dot(p67))
    print("p26: \n", p26)

    v_Th = virtualAngles(p26)
    As,Bs,Cs=compute_as_bs_cs(v_Th,p26)
    compute_aw_bw_cw(v_Th,As,Bs,Cs,r07)

def compute_aw_bw_cw(virtualAngles,As,Bs,Cs,r07):
    PSI = 0
    R03 = As* np.sin(PSI) + Bs * np.cos(PSI) + Cs   # Real rotation matrix
    print('R03',R03)

    tv34= tf.trMatrix(virtualAngles[3], 3)
    r34 =  tf.tr2rot(tv34) # Extracting rotation matrix from transformation matrix
    print('R34:\n',r34)

    # # Equation 20
    Aw = np.matmul(np.matmul(r34.T,As.T),r07)    # # Aw = np.transpose(R34)* np.transpose(As) * r07
    Bw = np.matmul(np.matmul(r34.T,Bs.T),r07)
    Cw = np.matmul(np.matmul(r34.T,Cs.T),r07)

def inv_theta(PSI):
    GC2 = 1
    a1 = GC2 * (As[1, 1] * np.sin(PSI) + Bs[1, 1] * np.cos(PSI) + Cs[1, 1])
    a2 = GC2 * (As[0, 0] * np.sin(PSI) + Bs[0, 1] * np.cos(PSI) + Cs[0, 1])
    theta_1 = np.arctan2(a1, a2)

    b1 = As[2, 1] * np.sin(PSI) + Bs[2, 1] * np.cos(PSI) + Cs[2, 1]
    b2 = np.arccos(b1)
    theta_2 = GC2 * b2
    print('theta_2:', theta_2 * 180 / math.pi)

    c1 = GC2 * (-As[2, 2] * np.sin(PSI) - Bs[2, 2] * np.cos(PSI) - Cs[2, 2])
    c2 = GC2 * (-As[2, 0] * np.sin(PSI) - Bs[2, 0] * np.cos(PSI) - Cs[2, 0])
    theta_3 = np.arctan2(c1, c2)
    print('theta_3:', theta_3 * 180 / math.pi)

    theta_4 = theta_4_virtual
    print('theta_4', theta_4 * 180 / math.pi)

    GC6 = 1
    # Equation 22
    d1 = GC6 * (Aw[1, 2] * np.sin(PSI) + Bw[1, 2] * np.cos(PSI) + Cw[1, 2])
    d2 = GC6 * (Aw[0, 2] * np.sin(PSI) + Bw[0, 2] * np.cos(PSI) + Cw[0, 2])
    theta_5 = np.arctan2(d1, d2)
    print('theta_5:', theta_5 * 180 / math.pi)

    # Equation 23
    e1 = Aw[2, 2] * np.sin(PSI) + Bw[2, 2] * np.cos(PSI) + Cw[2, 2]
    e2 = np.arccos(e1)
    theta_6 = GC6 * e2
    print('theta_6:', theta_6 * 180 / math.pi)

    # Eqution 24
    f1 = GC6 * (Aw[2, 1] * np.sin(PSI) + Bw[2, 1] * np.cos(PSI) + Cw[2, 1])
    f2 = GC6 * (-Aw[2, 0] * np.sin(PSI) - Bw[2, 0] * np.cos(PSI) - Cw[2, 0])
    theta_7 = np.arctan2(f1, f2)
    print('theta_7:', theta_7 * 180 / math.pi)


Cn = [[Cs[1, 1], -Cs[2, 2], Cw[1, 2], Cw[2, 1]]]
Bn = [[Bs[1, 1], -Bs[2, 2], Bw[1, 2], Bw[2, 1]]]
An = [[As[1, 1], -As[2, 2], Aw[1, 2], Aw[2, 1]]]

Cd = [[Cs[0, 1], -Cs[2, 0], Cw[0, 2], -Cw[2, 0]]]
Bd = [[Bs[0, 1], -Bs[2, 0], Bw[0, 2], -Bw[2, 0]]]
Ad = [[As[0, 1], -As[2, 0], Aw[0, 2], -Aw[2, 0]]]
at = []
bt =[]
ct = []

def psi(theta_limits, i, GC_2=1):
    ap = GC_2*((cd[i]-bd[i])*np.tan(theta_limits)+(bn[i]-cn[i]))
    bp = 2*GC_2*(ad[i]*(np.tan(theta_limits))- an[i])
    cp = GC_2*((bd[i]+cd[i])* (np.tan(theta_limits))-(bn[i]+cn[i]))
    PSI_p = (2*np.arctan((-bp + math.sqrt(bp**2-4*ap*cp))/(2*ap)))
    PSI_m = (2*np.arctan((-bp - math.sqrt(bp**2-4*ap*cp))/(2*ap)))
    return PSI_p,PSI_m

# For pivot joints
def pivotJoints(an, bn, cn, ad, bd, cd, GC2=1):
    for i in range(3):
        at[i] = GC2 * (an[i] * bn[i] - bn[i] * cn[i])
        bt[i] = GC2 * (an[i] * cd[i] - cn[i] * ad[i])
        ct[i] = GC2 * (an[i] * bd[i] - bn[i] * ad[i])

        jlimit_jsingularity = math.pow(at[i], 2) + math.pow(bt[i], 2) - math.pow(ct[i], 2)
        if jlimit_jsingularity == 0:
            print("Indeterminate Joint angles")
            PSI_singularity = 2 * np.arctan(at[i] / (bt[i] - ct[i]))
        elif jlimit_jsingularity > 0:
            print("With Stationary Points")
            PSI_stationary_pos = 2 * np.arctan(
                (at[i] + math.sqrt(math.pow(at[i], 2) + math.pow(bt[i], 2) - math.pow(ct[i], 2))) / (bt[i] - c[i]))
            PSI_stationary_neg = 2 * np.arctan(
                (at[i] + math.sqrt(math.pow(at[i], 2) + math.pow(bt[i], 2) - math.pow(ct[i], 2))) / (bt[i] - c[i]))
        elif jlimit_jsingularity < 0:
            print("Without Stationary Joints")
        # Determine phi value based on joint limits
        psi(Ulimit,i)
        psi(Llimit,i)

inv_theta(PSI)




