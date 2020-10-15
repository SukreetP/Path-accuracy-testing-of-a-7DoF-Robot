import math,cmath
import numpy as np
from numpy import linalg as la
from src import transformations as tf
NUM_JOINTS = 7

'''
### dbs = distance from base to shoulder distance_base_shoulder in mm
### dse = distance from shoulder to elbow in mm 
### dew = distance from elbow to wrist in mm 
### dwf = distance from wrist to flange in mm
'''
dbs = 340
dse = 400
dew = 400
dwf = 126
#DH Params
d = [dbs, 0, dse, 0, dew, 0, dwf]
a = [0, 0, 0, 0, 0, 0, 0]
al = [(-math.pi / 2), (math.pi / 2), (math.pi / 2), (-math.pi / 2), (-math.pi / 2), (math.pi / 2), 0]

##velocity profile in degree per second (changed for KUKA iiwa7 LBR R800)
max_vel_profile = [98.0, 98.0, 100.0, 130.0, 140.0, 180.0, 180.0]


# helper functions for direct_kinematics.py


def homogeneousTMatrix(theta):
    tmatrix = np.eye(4)
    for i in theta:
        tmatrix = np.matmul(tmatrix,trMatrix(i,theta.index(i)))
    return tmatrix


def convert_degree_to_radians(theta):
    return [i*math.pi/180 for i in theta]


def trMatrix(theta,i):
    transformation_m = np.asarray([[math.cos(theta), -(math.sin(theta)*math.cos(al[i])),
                                    math.sin(theta)*math.sin(al[i]), a[i]*math.cos(theta)],
                                   [math.sin(theta), math.cos(theta)*math.cos(al[i]),
                                    -(math.cos(theta)*math.sin(al[i])), a[i]*math.sin(theta)],
                                   [0, math.sin(al[i]), math.cos(al[i]), d[i]],
                                   [0, 0, 0, 1]])
    return transformation_m


def skewSym(vec):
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

# helper functions for inverse_kinematics.py


def virtualAngles(p26, GC4):
    p26_norm = la.norm(p26)
    #print("p26_norm : ", p26_norm)
    # print((p26_norm*p26_norm -(tf.dse*tf.dse)-(tf.dew*tf.dew))/(2*tf.dew*tf.dse))
    # Function to calculate joint angle 4_virtual
    theta_4_virtual = GC4 * (np.arccos((p26_norm * p26_norm - (tf.dse * dse) - (dew * dew)) / (2 * dew * dse)))
    theta_4_virtual_degrees = math.degrees(theta_4_virtual)
    #print("Joint angle 4 virtual in degrees", theta_4_virtual_degrees)

    #  theta_3_virtual is zero because shoulder-elbow vector and wrist-elbow vector are aligned in the same xy-plane.
    theta_3_virtual = 0
    #print("Joint 3 virtual : ", theta_3_virtual)

    r01_zplane = np.array([[0], [0], [1]], np.float32)
    # r01_zplane = tf.trMatrix(theta1,0)[0:3,2:3]
    #print("Rotation matrix R01,z :")
    #print(r01_zplane.flatten())

    p26xr01_zplane = np.cross(p26.flatten(), r01_zplane.flatten())
    #print("p26xr01_zplane : \n", p26xr01_zplane)
    # x and y component of p26
    p26_xplane = p26[0]
    p26_yplane = p26[1]
    p26_zplane = p26[2]

    if la.norm(p26xr01_zplane) > 0:
        theta_1_virtual = np.arctan2(p26_yplane, p26_xplane)
    elif la.norm(p26xr01_zplane) == 0:
        theta_1_virtual = 0
    #print("theta_1_virtual :", theta_1_virtual * 180 / math.pi)

    # Equation 6 :Calculation of Θ_2_v and Φ- angle formed between the shoulder-wrist vector(P26)and the shoulder-elbow vector(P24)
    angle_phi = np.arccos((math.pow(tf.dse, 2) + math.pow(p26_norm, 2) - math.pow(tf.dew, 2)) / (2 * tf.dse * p26_norm))
    #print('Angle phi :', angle_phi)

    ### Equation 7:
    # Function to calculate the angle between shoulder-wrist vector P26 and shoulder-elbow vector P24
    theta_2_virtual = np.arctan2(math.sqrt(math.pow(p26_xplane, 2) + math.pow(p26_yplane, 2)),
                                 p26_zplane) + GC4 * angle_phi
    #print('theta_2_virtual :', theta_2_virtual * 180 / math.pi)

    virtualTheta = np.asarray([theta_1_virtual, theta_2_virtual, theta_3_virtual, theta_4_virtual], np.float32)
    return virtualTheta


def auxillaryM(virtualTheta,p26,r07):
    # p26_unit = np.asarray(preprocessor.normalize(p26.T, norm='l2')  #unit =/= normalization. To find a unit vector you need: p26/p26_norm
    p26_unit = p26 / la.norm(p26)
    #print('p26_unit : ', p26_unit)
    p26_skew = skewSym(p26_unit.flatten())
    #print("p26_skew : \n", p26_skew)
    tv03 = homogeneousTMatrix(virtualTheta[0:3])
    #print("Tv03 \n", tv03)
    rv03 = tf.tr2rot(tv03)
    #print("Rv03 \n", rv03)

    As = np.matmul(p26_skew, rv03)
    Bs = np.matmul(-(np.matmul(p26_skew, p26_skew)), rv03)
    Cs = np.matmul(np.matmul(p26_unit, p26_unit.T), rv03)

    #print("As : \n", As)
    #print("Bs : \n", Bs)
    #print("Cs : \n", Cs)

    tv34 = tf.trMatrix(virtualTheta[3], 3)
    r34 = tf.tr2rot(tv34)
    #print('R34:\n', r34)

# # Equation 20
    Aw = np.matmul(np.matmul(r34.T, As.T), r07)
    Bw = np.matmul(np.matmul(r34.T, Bs.T), r07)
    Cw = np.matmul(np.matmul(r34.T, Cs.T), r07)

    #print("Aw : \n", Aw)
    #print("Bw : \n", Bw)
    #print("Cw : \n", Cw)

    return As, Bs, Cs, Aw, Bw, Cw


def jointAngles(v_Th, As, Bs, Cs, Aw, Bw, Cw, PSI, GC2, GC6):
    a1 = GC2 * (As[1, 1] * np.sin(PSI) + Bs[1, 1] * np.cos(PSI) + Cs[1, 1])
    a2 = GC2 * (As[0, 1] * np.sin(PSI) + Bs[0, 1] * np.cos(PSI) + Cs[0, 1])
    theta_1 = np.arctan2(a1, a2)
    if theta_1 * 180 / math.pi > 170 or theta_1 * 180 / math.pi < -170:
        #print("No solution exists within the limits")
        return None
    # print('theta_1:',theta_1*180/math.pi)

    b1 = As[2, 1] * np.sin(PSI) + Bs[2, 1] * np.cos(PSI) + Cs[2, 1]
    # print('theta_2_arcos_input:', b1)
    theta_2 = GC2 * np.arccos(b1)
    if theta_2 * 180 / math.pi > 120 or theta_2 * 180 / math.pi < -120:
        #print("No solution exists within the limits")
        return None
    # print('theta_2:', theta_2 * 180 / math.pi)

    c1 = GC2 * (-As[2, 2] * np.sin(PSI) - Bs[2, 2] * np.cos(PSI) - Cs[2, 2])
    c2 = GC2 * (-As[2, 0] * np.sin(PSI) - Bs[2, 0] * np.cos(PSI) - Cs[2, 0])
    theta_3 = np.arctan2(c1, c2)
    if theta_3 * 180 / math.pi > 170 or theta_3 * 180 / math.pi < -170:
        #print("No solution exists within the limits")
        return None
    # print('theta_3:', theta_3 * 180 / math.pi)

    theta_4 = v_Th[3]
    # print('theta_4', theta_4 * 180 / math.pi)
    if theta_4 * 180 / math.pi > 120 or theta_4 * 180 / math.pi < -120:
        #print("No solution exists within the limits")
        return None

    # Equation 22
    d1 = GC6 * (Aw[1, 2] * np.sin(PSI) + Bw[1, 2] * np.cos(PSI) + Cw[1, 2])
    d2 = GC6 * (Aw[0, 2] * np.sin(PSI) + Bw[0, 2] * np.cos(PSI) + Cw[0, 2])
    theta_5 = np.arctan2(d1, d2)
    if theta_5 * 180 / math.pi > 170 or theta_5 * 180 / math.pi < -170:
        #print("No solution exists within the limits")
        return None
    # print('theta_5:', theta_5 * 180 / math.pi)

    # Equation 23
    e1 = Aw[2, 2] * np.sin(PSI) + Bw[2, 2] * np.cos(PSI) + Cw[2, 2]
    # print('theta_2_arcos_input:', e1)
    theta_6 = GC6 * np.arccos(e1)
    if theta_6 * 180 / math.pi > 120 or theta_6 * 180 / math.pi < -120:
        #print("No solution exists within the limits")
        return None
    # print('theta_6:', theta_6 * 180 / math.pi)

    # Equation 24
    f1 = GC6 * (Aw[2, 1] * np.sin(PSI) + Bw[2, 1] * np.cos(PSI) + Cw[2, 1])
    f2 = GC6 * (-Aw[2, 0] * np.sin(PSI) - Bw[2, 0] * np.cos(PSI) - Cw[2, 0])
    theta_7 = np.arctan2(f1, f2)
    if theta_7 * 180 / math.pi > 175 or theta_7 * 180 / math.pi < -175:
        #print("No solution exists within the limits")
        return None
    # print('theta_7:',  theta_7* 180 / math.pi)

    if theta_6==0 and (theta_5 == 90 or theta_5 == -90 or theta_4 == 90) or (theta_2 == 0 and (theta_3 == +90 or theta_3 == 90)):
        #print("Singularity")
        return None
    theta = np.asarray([theta_1, theta_2, theta_3, theta_4, theta_5, theta_6, theta_7])
    #print("PSI = ", PSI)
    #print(theta)
    return theta


def limitSingularities(As, Bs, Cs, Aw, Bw, Cw, GC2, GC6):
    Cn = np.asarray([Cs[1, 1], -Cs[2, 2], Cw[1, 2], Cw[2, 1]], np.float32)
    Bn = np.asarray([Bs[1, 1], -Bs[2, 2], Bw[1, 2], Bw[2, 1]], np.float32)
    An = np.asarray([As[1, 1], -As[2, 2], Aw[1, 2], Aw[2, 1]], np.float32)

    Cd = np.asarray([Cs[0, 1], -Cs[2, 0], Cw[0, 2], -Cw[2, 0]], np.float32)
    Bd = np.asarray([Bs[0, 1], -Bs[2, 0], Bw[0, 2], -Bw[2, 0]], np.float32)
    Ad = np.asarray([As[0, 1], -As[2, 0], Aw[0, 2], -Aw[2, 0]], np.float32)
    # print(An[0],Bn[1],Cn[1],Ad,Bd,Cd)
    pivotJoints(An, Bn, Cn, Ad, Bd, Cd, GC2, GC6)


def pivotJoints(an, bn, cn, ad, bd, cd, GC2, GC6):
    psi_theta = []
    test_u = []
    test_l = []
    at = [0, 0, 0, 0]
    bt = [0, 0, 0, 0]
    ct = [0, 0, 0, 0]

    for i in range(4):
        # 0th, 1st, 2nd and 3rd position in an, bn, cn and ad, bd, cd corresponds to 1st, 3rd, 5th and 7th joint
        if i == 0 or i == 1:
            at[i] = GC2 * (an[i] * bn[i] - bn[i] * cn[i])
            bt[i] = GC2 * (an[i] * cd[i] - cn[i] * ad[i])
            ct[i] = GC2 * (an[i] * bd[i] - bn[i] * ad[i])
        else:
            at[i] = GC6 * (an[i] * bn[i] - bn[i] * cn[i])
            bt[i] = GC6 * (an[i] * cd[i] - cn[i] * ad[i])
            ct[i] = GC6 * (an[i] * bd[i] - bn[i] * ad[i])

        jlimit_jsingularity = at[i] ** 2 + bt[i] ** 2 - ct[i] ** 2
        print("jlimit_jsingularity", jlimit_jsingularity)
        if jlimit_jsingularity == 0:
            print("Indeterminate Joint angles")
            psi_singularity = 2 * np.arctan(at[i] / (bt[i] - ct[i]))
        elif jlimit_jsingularity > 0:
            print("With Stationary Points")
            psi_stationary_pos = 2 * np.arctan(
                (at[i] + math.sqrt(math.pow(at[i], 2) + math.pow(bt[i], 2) - math.pow(ct[i], 2))) / (bt[i] - ct[i]))
            psi_stationary_neg = 2 * np.arctan(
                (at[i] - math.sqrt(math.pow(at[i], 2) + math.pow(bt[i], 2) - math.pow(ct[i], 2))) / (bt[i] - ct[i]))
            print(psi_stationary_pos,psi_stationary_neg)
        elif jlimit_jsingularity < 0:
            print("Without Stationary Joints")

        Ulimit = [170, 120, 170, 120,170, 175]
        Llimit = [-170, -120, -170, -120, -170, -120, -175]
        # Determine phi value based on joint limits
        test_u.append(psi_pivot(Ulimit[i], an[i], bn[i], cn[i], ad[i], bd[i], cd[i], GC2))
        test_l.append(psi_pivot(Llimit[i], an[i], bn[i], cn[i], ad[i], bd[i], cd[i], GC2))
        # psi_theta.append(test_u)
        # print("PSI {} ranges from {}\n\t{}".format(i,test_u*180/math.pi,test_l[i]*180/math.pi))
        # psi_theta_3 = psi(Ulimit,3), psi(Llimit,3)
        # psi_theta_5 = psi(Ulimit,5), psi(Llimit,5)
        # psi_theta_7 = psi(Ulimit,7), psi(Llimit,7)
    print(np.asarray(test_l) * 180 / math.pi)
    print(np.asarray(test_u) * 180 / math.pi)


def psi_pivot(joint_limits, an, bn, cn, ad, bd, cd, GC2):
    ap = GC2 * ((cd - bd) * math.tan(joint_limits) + (bn - cn))
    bp = 2 * GC2 * (ad * math.tan(joint_limits) - an)
    cp = GC2 * ((bd + cd) * math.tan(joint_limits) - (bn + cn))
    psi_m = cmath.phase(2 * cmath.atan((-bp - cmath.sqrt(bp ** 2 - 4 * ap * cp)) / (2 * ap)))
    psi_p = cmath.phase(2 * cmath.atan((-bp + cmath.sqrt(bp ** 2 - 4 * ap * cp)) / (2 * ap)))
    print(psi_m * 180 / math.pi, psi_p * 180 / math.pi)
    return [psi_p, psi_m]


def psi_hinge(joint_limits, a, b, c):
    psi_p = 2 * np.arctan((a + math.sqrt(a ** 2 + b ** 2 - (c - np.cos(joint_limits)) ** 2)) / (
            np.cos(joint_limits) + b - c))
    psi_m = 2 * np.arctan((a - math.sqrt(a ** 2 + b ** 2 - (c - np.cos(joint_limits)) ** 2)) / (
            np.cos(joint_limits) + b - c))
    return psi_p, psi_m

def singularityCheck():
    #Joint_2 , joint 2&4 ,joint 4 joint 4,6 joint 6
    checkResults = True
    return checkResults

def lookat(new_pos, camera_pos, up_vec):

    # camera_pos is the target position and up vector is the initial positioning of Z axis of camera_pos
    # new_pos is the generated position xyz with in the region of camera fov

    f = (camera_pos - new_pos)
    f = f / la.norm(f)
    s = np.cross(f, up_vec)
    s = s / la.norm(s)
    u = np.cross(s, f)
    u = u / la.norm(u)

    m = np.zeros((4, 4))
    m[0, :-1] = s
    m[1, :-1] = u
    m[2, :-1] = -f
    m[-1, -1] = 1.0

    return m