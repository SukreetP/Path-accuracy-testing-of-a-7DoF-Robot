### Inverse Kinematics of LBR iiwa7 R800
import math
import numpy as np
from numpy import linalg as LA
#from uncertainties import ufloat


## Direct Kinematics
### DH Parameters

# distances
d  = [ 0.34, 0, 0.40, 0,0.40, 0, 0.126]
a =  [0,0,0,0,0,0,0]
#Alpha angle
al = [(-math.pi/2),(math.pi/2),(math.pi/2),(-math.pi/2),(-math.pi/2),(math.pi/2),0]

# Theta_3 should be zero
theta = [math.pi/2, math.pi/4 , 0 ,  math.pi/4, math.pi/2,math.pi/4, math.pi/2]
count = 0
i = 0
M = np.eye(4)
R = np.eye(4)

def Transformation_matrix(theta, i):
    m_transformation = np.asarray([[math.cos(theta),(-math.sin(theta))*(math.cos(al[i])),(math.sin(theta))*(math.sin(al[i])), a[i]*(math.cos(theta))],
                         [math.sin(theta),(math.cos(theta))*math.cos(al[i]),(-math.cos(theta))*math.sin(al[i]),a[i]*math.sin(theta)],
                         [0, math.sin(al[i]),math.cos(al[i]),d[i]],
                         [0, 0, 0, 1]])


    return m_transformation

def Transformation_matrix_virtual(theta_virtual, i):
    m_transformation = np.asarray([[math.cos(theta_virtual),(-math.sin(theta_virtual))*(math.cos(al[i])),(math.sin(theta_virtual))*(math.sin(al[i])), a[i]*(math.cos(theta_virtual))],
                         [math.sin(theta_virtual),(math.cos(theta_virtual))*math.cos(al[i]),(-math.cos(theta_virtual))*math.sin(al[i]),a[i]*math.sin(theta_virtual)],
                         [0, math.sin(al[i]),math.cos(al[i]),d[i]],
                         [0, 0, 0, 1]])


    return m_transformation

for i in range(0,7):
    print(Transformation_matrix_virtual(theta[i],i))
    M = np.dot(M,Transformation_matrix_virtual(theta[i],i))

transform = M[0:4,0:4]
print("Tranformation Matrix Product virtual:\n",transform)


'''
### dbs = distance from base to shoulder distance_base_shoulder
### dse = distance from shoulder to elbow
### dew = distance from elbow to wrist
### dwf = distance from wrist to flange
'''

'''
From here onwards it's all inverse kinematics
'''

base = np.array([[0, 0, 0.34]])
shoulder = np.array([[0, 0.4, 0]])
elbow = np.array([[0, 0, 0.4]])
wrist = np.array([[0, 0, 0.126]])
p02 = base.T   #Taking transpose to make it column vector
p24 = shoulder.T
p46 = elbow.T
p67 = wrist.T
#Printing different position vectors
print('p02:\n',p02)
print("P24:\n ",p24)
print("P46: \n",p46)
print("P67:\n ",p67)

### From direct kinematics..This result is calculated from Direct kinematics
dk_SixDPos_x=-0.0890955
dk_SixDPos_y= 0.282843
dk_SixDPos_z= 1.11194
dk_SixDPos_a=45
dk_SixDPos_b=0
dk_SixDPos_c=-90

### Calculate rotation matrix r07
alpha = math.radians(dk_SixDPos_a)
beta = math.radians(dk_SixDPos_b)
gamma = math.radians(dk_SixDPos_c)

r11 = math.cos(beta) * math.cos(gamma);
r12 = math.sin(alpha) * math.sin(beta) * math.cos(gamma) - math.cos(alpha) * math.sin(gamma)
r13 = math.cos(alpha) * math.sin(beta) * math.cos(gamma) + math.sin(alpha) * math.sin(gamma)
r21 = math.cos(beta) * math.sin(gamma)
r22 = math.sin(alpha) * math.sin(beta) * math.sin(gamma) + math.cos(alpha) * math.cos(gamma)
r23 = math.cos(alpha) * math.sin(beta) * math.sin(gamma) - math.sin(alpha) * math.cos(gamma)
r31 = -math.sin(beta)
r32 = math.sin(alpha) * math.cos(beta)
r33 = math.cos(alpha) * math.cos(beta)

r07=np.array([[r11,r12,r13],[r21,r22,r23],[r31,r32,r33]])  # Row-wise creation of array from elements
print('Rotational matrix r07:\n',r07)


### check r31 because the sign changed
###### changed -math.sin to math.sin to get the needed sign

### p07 is the position coordinates x,y,z from total transformation matrix. Calculated from previous direct kinematics.
p07=np.array([[0],[0.2],[1.11]])
print("p07:\n",p07)

# Equation 3

p26=p07-p02-(r07.dot(p67))
print("p26: \n", p26)

####Equation 4 (Elbow redundancy)
### global configuration gc(k) equal to theta (joint) 2,4,6 are 1, any other value below 0 is -1
p26_norm = LA.norm(p26)
p26_norm_squared = p26_norm * p26_norm
print(p26_norm_squared)
global_coordinate_4=1
distance_elbow_wrist=0.4
distance_shoulder_elbow=0.4

### Function to calculate joint angle 4_virtual
theta_4_virtual = global_coordinate_4 * (np.arccos(p26_norm_squared-(distance_shoulder_elbow*distance_shoulder_elbow)-(distance_elbow_wrist*distance_elbow_wrist)/(2*distance_elbow_wrist*distance_shoulder_elbow)))
theta_4_virtual_degrees =math.degrees(theta_4_virtual)
print("Joint angle 4 virtual in degrees:\n",theta_4_virtual_degrees)

###  theta_3_virtual is zero because shoulder-elbow vector and wrist-elbow vector are aligned in the same xy-plane.
theta_3_virtual_degress = 0
print("Joint 3 virtual:\n",theta_3_virtual_degress)

#Equation 5
transform = Transformation_matrix(theta[0],0)
print("Tranformation Matrix Product:\n", transform)
rotation_matrix_0_to_1 = transform[0:3, 0:3]
print("Rotation matrix R01:\n",rotation_matrix_0_to_1)

r01_zplane = rotation_matrix_0_to_1[0:3, 2:3]
print("Rotation matrix R01,z:\n",r01_zplane)

# r01_z_flattened = np.ndarray.flatten(r01_zplane)

# ### theta_1_virtual calcultion
print('Dimension of p26',p26.shape)
print('Dimension of r01_z',r01_zplane.shape)
p26_cross_r01_zplane = np.cross(p26.flatten(),r01_zplane.flatten())
p26_cross_R01_zplane_norm =  LA.norm(p26_cross_r01_zplane)


# x and y component of p26
p26_xplane = p26[0]
p26_yplane = p26[1]

if(p26_cross_R01_zplane_norm == 0):
    theta_1_virtual= 0
elif(p26_cross_R01_zplane_norm> 0):
    theta_1_virtual=np.arctan2(p26_yplane, p26_xplane)
print("theta_1_virtual:\n",math.degrees(theta_1_virtual))


###Equation 6 :Calculation of Θ_2_v and Φ- angle formed between the shoulder-wrist vector(P26)and the shoulder-elbow vector(P24)

angle_phi = np.arccos(((distance_shoulder_elbow*distance_shoulder_elbow)+p26_norm_squared-(distance_elbow_wrist*distance_shoulder_elbow))/(2*distance_shoulder_elbow*p26_norm))
print('Angle phi:\n',angle_phi)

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
second_term = global_coordinate_4 * angle_phi
theta_2_virtual = first_term + second_term
print('theta_2_virtual:\n',theta_2_virtual)


#Equation 12
'''
p26_norm was already calculated for equation 4
'''
# In order to calculate Equation (14) we need following parameters
p26_hat = p26/p26_norm   #Unit vector
# p26_hat_transpose = np.transpose(p26_hat)
a1 = p26_hat[0]
print('a1',a1)
b1 = p26_hat[1]
print(b1)
c1 = p26_hat[2]
print(c1)
'''
 K is alias for p26_hat_cross. Refer to defination of skew-symettric matrix for better understanding
'''
k =  np.array([(0,-c1,b1),(c1,0,-a1),(-b1,a1,0)])
print('k',k)
k_squared = np.matmul(k,k)
k_transposed = np.transpose(k)

### Equation (14)
# shi = input("Enter value for arm angle i.e. shi :\n ")
shi = 1

I = np.eye(3)
# Rodrigues Rotation Formula
R0shi = I + np.sin(shi)*k + (1-np.cos(shi)) * np.matmul(k,k)
print("R0shi:\n",R0shi)
# Creating R03v
Tv0_1 = Transformation_matrix(theta_1_virtual,0) # Function call
Tv1_2 = Transformation_matrix(theta_2_virtual,1)
Tv2_3 = Transformation_matrix(theta_3_virtual_degress,2)
Tv02 = np.matmul(Tv0_1,Tv1_2)
Tv03 = np.matmul(Tv02,Tv2_3)
print ('Transformation matrix for extracting R03v',Tv03)

R03v =Tv03[0:3,0:3]
print('x is the R03v',R03v)

As = np.matmul(k,R03v)
Bs = np.matmul(-k_squared,R03v)
k_times_k_transposed = np.matmul(k,k_transposed)
Cs = np.matmul(k_times_k_transposed,R03v)

R03 = As* np.sin(shi) + Bs * np.cos(shi) + Cs   # Real rotation matrix
print('R03',R03)

GC2 = 1
#Equation 17
a1 = GC2*(As[1, 1]*np.sin(shi) + Bs[1, 1] * np.cos(shi) + Cs[1,1])
a2 = GC2*(As[0,0]*np.sin(shi) + Bs[0,1]*np.cos(shi) + Cs[0,1])
theta_1 = np.arctan2(a1,a2)
print('theta_1:',math.degrees(theta_1))

#Equation 18

b1 = As[2, 1] * np.sin(shi) + Bs[2, 1] * np.cos(shi) + Cs[2, 1]
b2 = np.arccos(b1)
theta_2 = GC2 * b2
print('theta_2:',math.degrees(theta_2))
# Equation 19


c1 = GC2*(-As[2, 2]*np.sin(shi) - Bs[2, 2] * np.cos(shi) - Cs[2,2])
c2 = GC2*(-As[2,0]*np.sin(shi) - Bs[2,0]*np.cos(shi) - Cs[2,0])
theta_3 = np.arctan2(c1,c2)
print('theta_3:',math.degrees(theta_3))

theta_4 =theta_4_virtual
print('theta_4:',math.degrees(theta_4))

# Creating R34
T0_1 = Transformation_matrix(theta_1_virtual,0) 
T1_2 = Transformation_matrix(theta_2_virtual,1)
Tv2_3 = Transformation_matrix(theta_3_virtual_degress,2)
Tv02 = np.matmul(Tv0_1,Tv1_2)
Tv03 = np.matmul(Tv02,Tv2_3)
print ('Transformation matrix for extracting R03v',Tv03)


T34v= Transformation_matrix(theta_4_virtual, 3)   
print ('Transformation matrix for extracting R34',T34v)

R34 =T34v[0:3,0:3]   # Extracting rotation matrix from transformation matrix
print('R34:\n',R34)

# # Equation 20
Aw = np.matmul(np.matmul(R34.T,As.T),r07)    # # Aw = np.transpose(R34)* np.transpose(As) * r07
Bw = np.matmul(np.matmul(R34.T,Bs.T),r07)
Cw = np.matmul(np.matmul(R34.T,Cs.T),r07)



GC6 = 1
#Equation 22
d1 = GC6*(Aw[1, 2]*np.sin(shi) + Bw[1, 2] * np.cos(shi) + Cw[1,2])
d2 = GC6*(Aw[0,2]*np.sin(shi) + Bw[0,2]*np.cos(shi) + Cw[0,2])
theta_5 = np.arctan2(d1,d2)
print('theta_5:',math.degrees(theta_5))

#Equation 23
e1 = Aw[2, 2] * np.sin(shi) + Bw[2, 2] * np.cos(shi) + Cw[2, 2]
e2 = np.arccos(e1)
theta_6 = GC6 * e2
print('theta_6:',math.degrees(theta_6))

#Eqution 24
f1 = GC6*(Aw[2,1]*np.sin(shi) + Bw[2,1] * np.cos(shi) - Cw[2,1])
f2 = GC6*(-Aw[2,0]*np.sin(shi) - Bw[2,0]*np.cos(shi) - Cw[2,0])
theta_7 = np.arctan2(f1,f2)
print('theta_7:',math.degrees(theta_7))

'''Joint Limits and Singularities'''
# TODO : Define GC_K
#theta as function of shi...Equation (26) and (27)

# An,Bn and Cn are signed input of first parameter of atan2 in Equation 17,19 and 22
An = np.sign(a1)
Bn = np.sign(c1)
Cn = np.sign(d1)

# Ad,Bd and Cd are signed input of first parameter in Equation 17,19 and 22
Ad = np.sign(a2)
Bd = np.sign(c2)
Cd = np.sign(d2)

#a,b,c are signed coefficients of acos
a = np.sign(b1)
b= 0   # NOT SURE..Taking it as zero as it corresponds to theta_4
c = np.sign(e1)
def jointPositionAsArmAngle(shi):
    for i in range(7):
      if (i % 2 != 0):
         g1 = GC_k*(An*np.sin(shi) + Bn * np.cos(shi) + Cn)    #GC_k has 1 or -1 value depending on value of Joint
         g2 = GC_k*(Ad*np.sin(shi) + Bd*np.cos(shi) + Cd)       # NOTE: K=2 for i=1,2,3 and K= 6 for i=5,6,7
         theta_shi = np.arctan2(g1,g2)

      elif((i% 2 == 0) and (i!=4)):
          h1 = a * np.sin(shi) + b * np.cos(shi) + c
          h2 = np.arccos(h1)
          theta_shi = GC_k * h2

    return theta_shi
# Equation (30)
GC_k=1
At = GC_k*(Cn*Bd-Bn*Cd)
Bt = GC_k*(An*Cd-Cn*Ad)
Ct = GC_k*(An*Bd-Bn*Ad)

stationaryPoint_condition = At*At+Bt*Bt-Ct*Ct

def stationaryPoint(At,Bt,Ct):
    num = ufloat(At,math.sqrt(At*At+Bt*Bt+Ct*Ct))
    den = Bt-Ct
    stationaryPoint = 2 * np.arctan2(num/den)
    return stationaryPoint

def stationaryPointCondition(At,Bt,Ct):
    if stationaryPoint_condition>0:
        Condition = 'With Stationary Points'
    elif stationaryPoint_condition <0:
        Condition = 'Without Stationary Points'
    elif stationaryPoint_condition == 0:
        Condition = 'Indeterminate joint angle'
    return Condition
# def stationaryPointCondition(At,Bt,Ct):
#     if stationaryPoint_condition>0:
#         print('With Stationary Points')
#     elif stationaryPoint_condition <0:
#         print('Without Stationary Points')
#     elif stationaryPoint_condition == 0:
#         print('Indeterminate joint angle')
#     return

print(stationaryPoint_condition)
'''Condition with indeterminate joint angle implies singularity'''
shi_singular_ = At/Bt-Ct
shi_singular = np.arctan2(shi_singular_)  # AS PER FORMULA IN PDF
'''Avoiding singularity is done by avoiding interval containing singular arm angle i.e. [shi_singular - delta, shi_singular +delta....
Delta value is either constant or variable depending on tolerance threshold'''


def inv_theta(shi):
    GC2 = 1
    a1 = GC2 * (As[1, 1] * np.sin(shi) + Bs[1, 1] * np.cos(shi) + Cs[1, 1])
    a2 = GC2 * (As[0, 0] * np.sin(shi) + Bs[0, 1] * np.cos(shi) + Cs[0, 1])
    theta_1 = np.arctan2(a1, a2)

    b1 = As[2, 1] * np.sin(shi) + Bs[2, 1] * np.cos(shi) + Cs[2, 1]
    b2 = np.arccos(b1)
    theta_2 = GC2 * b2
    print('theta_2:', theta_2 * 180 / math.pi)

    c1 = GC2 * (-As[2, 2] * np.sin(shi) - Bs[2, 2] * np.cos(shi) - Cs[2, 2])
    c2 = GC2 * (-As[2, 0] * np.sin(shi) - Bs[2, 0] * np.cos(shi) - Cs[2, 0])
    theta_3 = np.arctan2(c1, c2)
    print('theta_3:', theta_3 * 180 / math.pi)

    theta_4 = theta_4_virtual
    print('theta_4', theta_4 * 180 / math.pi)

    GC6 = 1
    # Equation 22
    d1 = GC6 * (Aw[1, 2] * np.sin(shi) + Bw[1, 2] * np.cos(shi) + Cw[1, 2])
    d2 = GC6 * (Aw[0, 2] * np.sin(shi) + Bw[0, 2] * np.cos(shi) + Cw[0, 2])
    theta_5 = np.arctan2(d1, d2)
    print('theta_5:', theta_5 * 180 / math.pi)

    # Equation 23
    e1 = Aw[2, 2] * np.sin(shi) + Bw[2, 2] * np.cos(shi) + Cw[2, 2]
    e2 = np.arccos(e1)
    theta_6 = GC6 * e2
    print('theta_6:', theta_6 * 180 / math.pi)

    # Eqution 24
    f1 = GC6 * (Aw[2, 1] * np.sin(shi) + Bw[2, 1] * np.cos(shi) - Cw[2, 1])
    f2 = GC6 * (-Aw[2, 0] * np.sin(shi) - Bw[2, 0] * np.cos(shi) - Cw[2, 0])
    theta_7 = np.arctan2(f1, f2)
    print('theta_7:', theta_7 * 180 / math.pi)


Cn = [[Cs[1, 1], -Cs[2, 2], Cw[1, 2], Cw[2, 1]]]
Bn = [[Bs[1, 1], -Bs[2, 2], Bw[1, 2], Bw[2, 1]]]
An = [[As[1, 1], -As[2, 2], Aw[1, 2], Aw[2, 1]]]

Cd = [[Cs[0, 1], -Cs[2, 0], Cw[0, 2], -Cw[2, 0]]]
Bd = [[Bs[0, 1], -Bs[2, 0], Bw[0, 2], -Bw[2, 0]]]
Ad = [[As[0, 1], -As[2, 0], Aw[0, 2], -Aw[2, 0]]]


def phi(theta_limits,i):
    ap = GC_2*((cd[i]-bd[i])*np.tan(theta_limits)+(bn[i]-cn[i]))
    bp = 2*GC_2*(ad[i]*(np.tan(theta_limits))- an[i])
    cp = GC_2*((bd[i]+cd[i])* (np.tan(theta_limits))-(bn[i]+cn[i]))
    shi_p = (2*np.arctan((-bp + math.sqrt(bp**2-4*ap*cp))/(2*ap)))
    shi_m = (2*np.arctan((-bp - math.sqrt(bp**2-4*ap*cp))/(2*ap)))
    return shi_p,shi_m

# For pivot joints
def pivotJoints(an, bn, cn, ad, bd, cd):
    for i in range(3):
        at[i] = GC2 * (an[i] * bn[i] - bn[i] * cn[i])
        bt[i] = GC2 * (an[i] * cd[i] - cn[i] * ad[i])
        ct[i] = GC2 * (an[i] * bd[i] - bn[i] * ad[i])

        jlimit_jsingularity = math.pow(at[i], 2) + math.pow(bt[i], 2) - math.pow(ct[i], 2)
        if jlimit_jsingularity == 0:
            print("Indeterminate Joint angles")
            shi_singularity = 2 * np.arctan(at[i] / (bt[i] - ct[i]))
        elif jlimit_jsingulatity > 0:
            print("With Stationary Points")
            shi_stationary_pos = 2 * np.arctan(
                (at[i] + math.sqrt(math.pow(at[i], 2) + math.pow(bt[i], 2) - math.pow(ct[i], 2))) / (bt[i] - c[i]))
            shi_stationary_neg = 2 * np.arctan(
                (at[i] + math.sqrt(math.pow(at[i], 2) + math.pow(bt[i], 2) - math.pow(ct[i], 2))) / (bt[i] - c[i]))
        elif jlimit_jsingularity < 0:
            print("Without Stationary Joints")
        # Determine phi value based on joint limits
        phi(Ulimit,i)
        phi(Llimit,i)


