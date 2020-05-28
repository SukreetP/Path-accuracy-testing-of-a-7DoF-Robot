### Inverse Kinematics of LBR iiwa7 R800
import math,cmath
import numpy as np
from numpy import linalg as la
from src import transformations as tf
from sklearn import preprocessing

'''Input: theta_2 or theta_4 or theta_6
   Output: GCK, either 1 or -1
'''


def global_coordinate(theta):
    if theta > 0 or theta == 0:
        return 1
    elif theta < 0:
        return -1


def virtualAngles(p26,theta1,GC4):

    p26_norm = la.norm(p26)
    print("p26_norm : ", p26_norm)
    #print((p26_norm*p26_norm -(tf.dse*tf.dse)-(tf.dew*tf.dew))/(2*tf.dew*tf.dse))
    ### Function to calculate joint angle 4_virtual
    theta_4_virtual = GC4*(np.arccos((p26_norm*p26_norm-(tf.dse*tf.dse)-(tf.dew*tf.dew))/ (2*tf.dew*tf.dse)))
    theta_4_virtual_degrees = math.degrees(theta_4_virtual)
    print("Joint angle 4 virtual in degrees", theta_4_virtual_degrees)

    ###  theta_3_virtual is zero because shoulder-elbow vector and wrist-elbow vector are aligned in the same xy-plane.
    theta_3_virtual = 0
    print("Joint 3 virtual : ",theta_3_virtual)

    r01_zplane = np.array([[-np.sin(theta1)],[np.cos(theta1)],[0]],np.float32)
    #r01_zplane = tf.trMatrix(theta1,0)[0:3,2:3]
    print("Rotation matrix R01,z :")
    print(r01_zplane.flatten())

    p26xr01_zplane = np.cross(p26.flatten(),r01_zplane.flatten())
    print("p26xr01_zplane : \n",p26xr01_zplane)
    # x and y component of p26
    p26_xplane = p26[0]
    p26_yplane = p26[1]
    p26_zplane = p26[2]

    if la.norm(p26xr01_zplane) > 0:
        theta_1_virtual = np.arctan2(p26_yplane, p26_xplane)
    elif la.norm(p26xr01_zplane) == 0:
        theta_1_virtual = 0
    print("theta_1_virtual :",theta_1_virtual*180/math.pi)

    ###Equation 6 :Calculation of Θ_2_v and Φ- angle formed between the shoulder-wrist vector(P26)and the shoulder-elbow vector(P24)
    angle_phi = np.arccos((math.pow(tf.dse,2)+math.pow(p26_norm,2)-math.pow(tf.dew,2))/(2*tf.dse*p26_norm))
    print('Angle phi :',angle_phi)

    ### Equation 7:
    ### Function to calculate the angle between shoulder-wrist vector P26 and shoulder-elbow vector P24
    theta_2_virtual = np.arctan2(math.sqrt(math.pow(p26_xplane,2)+math.pow(p26_yplane,2)), p26_zplane) + GC4*angle_phi
    print('theta_2_virtual :',theta_2_virtual*180/math.pi)

    virtualTheta = np.asarray([theta_1_virtual,theta_2_virtual,theta_3_virtual,theta_4_virtual],np.float32)
    return virtualTheta


def auxillaryM (virtualTheta,p26,r07,PSI):

    #p26_unit = np.asarray(preprocessing.normalize(p26.T, norm='l2')  #unit =/= normalization. To find a unit vector you need: p26/p26_norm
    p26_unit = p26/la.norm(p26)
    print('p26_unit : ',p26_unit)
    p26_skew = tf.skewSym(p26_unit.flatten())
    print("p26_skew : \n", p26_skew)

    '''
    R0_PSI = np.eye(3)+(np.sin(PSI))*p26_skew+(1-np.cos(PSI))*np.matmul(p26_skew,p26_skew)
    print("R0_PSI")
    print(R0_PSI)
    '''

    tv03 = tf.homogenousTMatrix(virtualTheta[0:3])
    print("Tv03 \n",tv03)
    rv03 = tf.tr2rot(tv03)
    print("Rv03 \n",rv03)

    As = np.matmul(p26_skew, rv03)
    Bs = np.matmul(-(np.matmul(p26_skew,p26_skew)), rv03)
    Cs = np.matmul(np.matmul(p26_unit,p26_unit.T), rv03)

    print("As : \n",As)
    print("Bs : \n",Bs)
    print("Cs : \n",Cs)

    '''
    R03 = As * np.sin(PSI) + Bs * np.cos(PSI) + Cs  # Real rotation matrix
    print('R03', R03)
    '''

    tv34 = tf.trMatrix(virtualTheta[3], 3)
    r34 = tf.tr2rot(tv34)
    print('R34:\n', r34)

    # # Equation 20
    Aw = np.matmul(np.matmul(r34.T, As.T), r07)
    Bw = np.matmul(np.matmul(r34.T, Bs.T), r07)
    Cw = np.matmul(np.matmul(r34.T, Cs.T), r07)

    print("Aw : \n", Aw)
    print("Bw : \n", Bw)
    print("Cw : \n", Cw)

    return As,Bs,Cs,Aw,Bw,Cw


def jointAngles(v_Th, As, Bs, Cs, Aw, Bw, Cw, PSI,GC2,GC6):

    a1 = GC2 * (As[1, 1]*np.sin(PSI) + Bs[1, 1]*np.cos(PSI) + Cs[1, 1])
    a2 = GC2 * (As[0, 1]*np.sin(PSI) + Bs[0 , 1]*np.cos(PSI) + Cs[0, 1])
    theta_1 = np.arctan2(a1, a2)
    if theta_1*180/math.pi > 170 or theta_1*180/math.pi < -170:
        print("No solution exists within the limits")
        return None
    #print('theta_1:',theta_1*180/math.pi)

    b1 = As[2, 1]*np.sin(PSI) + Bs[2, 1]*np.cos(PSI) + Cs[2, 1]
    #print('theta_2_arcos_input:', b1)
    theta_2 = GC2 * np.arccos(b1)
    if theta_2*180/math.pi > 120 or theta_2*180/math.pi < -120:
        print("No solution exists within the limits")
        return None
    #print('theta_2:', theta_2 * 180 / math.pi)

    c1 = GC2 * (-As[2, 2]*np.sin(PSI) - Bs[2, 2]*np.cos(PSI) - Cs[2, 2])
    c2 = GC2 * (-As[2, 0]*np.sin(PSI) - Bs[2, 0]*np.cos(PSI) - Cs[2, 0])
    theta_3 = np.arctan2(c1,c2)
    if theta_3*180/math.pi > 170 or theta_3*180/math.pi < -170:
        print("No solution exists within the limits")
        return None
    #print('theta_3:', theta_3 * 180 / math.pi)

    theta_4 = v_Th[3]
    #print('theta_4', theta_4 * 180 / math.pi)


    # Equation 22
    d1 = GC6 * (Aw[1, 2]*np.sin(PSI) + Bw[1, 2]*np.cos(PSI) + Cw[1, 2])
    d2 = GC6 * (Aw[0, 2]*np.sin(PSI) + Bw[0, 2]*np.cos(PSI) + Cw[0, 2])
    theta_5 = np.arctan2(d1, d2)
    if theta_5*180/math.pi > 170 or theta_5*180/math.pi < -170:
        print("No solution exists within the limits")
        return None
    #print('theta_5:', theta_5 * 180 / math.pi)

    # Equation 23
    e1 = Aw[2, 2]*np.sin(PSI) + Bw[2, 2]*np.cos(PSI) + Cw[2, 2]
    #print('theta_2_arcos_input:', e1)
    theta_6 = GC6 * np.arccos(e1)
    if theta_6*180/math.pi > 120 or theta_6*180/math.pi < -120:
        print("No solution exists within the limits")
        return None
    #print('theta_6:', theta_6 * 180 / math.pi)

    # Eqution 24
    f1 = GC6 * (Aw[2, 1]*np.sin(PSI) + Bw[2, 1]*np.cos(PSI) + Cw[2, 1])
    f2 = GC6 * (-Aw[2, 0]*np.sin(PSI) - Bw[2, 0]*np.cos(PSI) - Cw[2, 0])
    theta_7 = np.arctan2(f1, f2)
    if theta_7*180/math.pi > 175 or theta_7*180/math.pi < -175:
        print("No solution exists within the limits")
        return None
    #print('theta_7:',  theta_7* 180 / math.pi)

    theta = np.asarray([theta_1,theta_2,theta_3,theta_4,theta_5,theta_6,theta_7])
    print(theta*180/math.pi)
    return theta


def psi_pivot(joint_limits,an,bn,cn,ad,bd,cd,GC2):
    ap = GC2 * ((cd - bd) * math.tan(joint_limits) + (bn - cn))
    bp = 2 * GC2 * (ad * math.tan(joint_limits) - an)
    cp = GC2 * ((bd + cd) * math.tan(joint_limits) - (bn + cn))
    psi_m = cmath.phase(2 * cmath.atan((-bp- cmath.sqrt(bp**2 - 4*ap*cp)) / (2*ap)))
    psi_p = cmath.phase(2 * cmath.atan((-bp+ cmath.sqrt(bp ** 2 - 4 * ap * cp)) / (2 * ap)))
    print(psi_m*180/math.pi,psi_p*180/math.pi)
    return [psi_p, psi_m]


def psi_hinge(joint_limits,a,b,c):
    psi_p = 2 * np.arctan((a + math.sqrt(a ** 2 + b ** 2 - (c - np.cos(joint_limits)) ** 2)) / (
            np.cos(joint_limits) + b - c))
    psi_m = 2 * np.arctan((a - math.sqrt(a ** 2 + b ** 2 - (c - np.cos(joint_limits)) ** 2)) / (
            np.cos(joint_limits) + b- c))
    return psi_p, psi_m


def pivotJoints(an, bn, cn, ad, bd, cd,GC2,GC6):
    psi_theta = []
    test_u = []
    test_l = []
    at = [0,0,0,0]
    bt = [0,0,0,0]
    ct = [0,0,0,0]

    for i in range(4):
        # 0th, 1st, 2nd and 3rd position in an, bn, cn and ad, bd, cd corresponds to 1st, 3rd, 5th and 7th joint
        if i == 0 or i == 1:
            at[i] = GC2*(an[i]*bn[i] - bn[i]*cn[i])
            bt[i] = GC2*(an[i]*cd[i] - cn[i]*ad[i])
            ct[i] = GC2*(an[i]*bd[i] - bn[i]*ad[i])
        else:
            at[i] = GC6*(an[i]*bn[i] - bn[i]*cn[i])
            bt[i] = GC6*(an[i]*cd[i] - cn[i]*ad[i])
            ct[i] = GC6*(an[i]*bd[i] - bn[i]*ad[i])

        jlimit_jsingularity = at[i]**2 + bt[i]**2 - ct[i]**2
        print("jlimit_jsingularity",jlimit_jsingularity)
        if jlimit_jsingularity == 0:
            print("Indeterminate Joint angles")
            psi_singularity = 2 * np.arctan(at[i] / (bt[i] - ct[i]))
        elif jlimit_jsingularity > 0:
            print("With Stationary Points")
            psi_stationary_pos = 2 * np.arctan(
                (at[i] + math.sqrt(math.pow(at[i], 2) + math.pow(bt[i], 2) - math.pow(ct[i], 2))) / (bt[i] - ct[i]))
            psi_stationary_neg = 2 * np.arctan(
                (at[i] - math.sqrt(math.pow(at[i], 2) + math.pow(bt[i], 2) - math.pow(ct[i], 2))) / (bt[i] - ct[i]))
        elif jlimit_jsingularity < 0:
            print("Without Stationary Joints")

        Ulimit = [170,120,170,120,175]
        Llimit = [-170,-120,-170,-120,-170,-120,-175]
        # Determine phi value based on joint limits
        test_u.append(psi_pivot(Ulimit[i], an[i], bn[i], cn[i], ad[i], bd[i], cd[i],GC2))
        test_l.append(psi_pivot(Llimit[i],an[i], bn[i], cn[i], ad[i], bd[i], cd[i],GC2))
        #psi_theta.append(test_u)
        #print("PSI {} ranges from {}\n\t{}".format(i,test_u*180/math.pi,test_l[i]*180/math.pi))
        #psi_theta_3 = psi(Ulimit,3), psi(Llimit,3)
        #psi_theta_5 = psi(Ulimit,5), psi(Llimit,5)
        #psi_theta_7 = psi(Ulimit,7), psi(Llimit,7)
    print(np.asarray(test_l)*180/math.pi)
    print(np.asarray(test_u)*180/math.pi)


def limitSingularities(As, Bs, Cs, Aw, Bw, Cw,GC2,GC6):
    Cn = np.asarray([Cs[1, 1], -Cs[2, 2], Cw[1, 2], Cw[2, 1]],np.float32)
    Bn = np.asarray([Bs[1, 1], -Bs[2, 2], Bw[1, 2], Bw[2, 1]],np.float32)
    An = np.asarray([As[1, 1], -As[2, 2], Aw[1, 2], Aw[2, 1]],np.float32)

    Cd = np.asarray([Cs[0, 1], -Cs[2, 0], Cw[0, 2], -Cw[2, 0]],np.float32)
    Bd = np.asarray([Bs[0, 1], -Bs[2, 0], Bw[0, 2], -Bw[2, 0]],np.float32)
    Ad = np.asarray([As[0, 1], -As[2, 0], Aw[0, 2], -Aw[2, 0]],np.float32)
    #print(An[0],Bn[1],Cn[1],Ad,Bd,Cd)
    pivotJoints(An,Bn,Cn,Ad,Bd,Cd,GC2,GC6)


def inverseKinematics(x,y,z,a,b,c,joints):

    GC2 = global_coordinate(joints[1])
    GC4 = global_coordinate(joints[3])
    GC6 = global_coordinate(joints[5])
    print(GC2, GC4, GC6)

    ### p07 is the position coordinates x,y,z as column vector
    p07=np.array([[x],[y],[z]])
    print("p07:\n",p07)

    ###r07 is the rotation matrix from euler angles a,b,c
    r07 = tf.euler2rot([a,b,c])
    print("r07 :\n",r07)

    t0_7 = tf.homogenousTMatrix(theta)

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

    #Equation 3
    p26 = np.asarray(p07-p02-np.matmul(r07, p67))
    print("p26:",p26)

    v_Th = virtualAngles(p26,joints[0],GC4)
    print('Virtual Angles:',v_Th*180/math.pi)
    PSI = [0,90*math.pi/180,-90*math.pi/180]
    As,Bs,Cs,Aw,Bw,Cw = auxillaryM(v_Th,p26,r07,PSI)
    limitSingularities(As,Bs,Cs,Aw,Bw,Cw,GC2,GC6)
    #jointAngles(v_Th,As,Bs,Cs,Aw,Bw,Cw,PSI[0],GC2,GC6)
    for PSI in range(-180,180,1):
        print("PSI = ",PSI)
        jointAngles(v_Th, As, Bs, Cs, Aw, Bw, Cw, PSI*math.pi/180 ,GC2,GC6)
    #jointAngles(v_Th, As, Bs, Cs, Aw, Bw, Cw, PSI[2],GC2,GC6)

theta = [30*math.pi/180,-45*math.pi/180,60*math.pi/180,75*math.pi/180,-20*math.pi/180,95*math.pi/180,-80*math.pi/180]
inverseKinematics(-299.08957306,-542.70041488,678.83033423,0.02228755,-0.32473277,0.09474228, theta)




