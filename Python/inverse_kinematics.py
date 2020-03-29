### Inverse Kinematics of LBR iiwa7 R800

import math
import numpy as np

### DH Parameters

d=[0, 0.34, 0, 0.40, 0,0.40, 0, 0.126]
a= [0,0,0,0,0,0,0,0]
al=[0,(-math.pi/2),(math.pi/2),(math.pi/2),(-math.pi/2),(-math.pi/2),(math.pi/2),0]

theta = [math.radians(0), math.radians(0), math.radians(0),  math.radians(0), math.radians(0),  math.radians(0), math.radians(0), math.radians(0)]
count = 0
i = 0
N = np.eye(4)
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


### dbs = distance from base to shoulder
### dse = distance from shoulder to elbow
### dew = distance from elbow to wrist
### dwf = distance from wrist to flange

### Function to calculate joint angle 4_virtual
def angle_of_joint_4_virtual(global_coordinate_4,square_of_magnitude_vector,distance_between_shoulder_and_elbow,distance_between_elbow_and_wrist):
    numerator = square_of_magnitude_vector - (distance_between_shoulder_and_elbow ** 2) - (distance_between_elbow_and_wrist ** 2)
    denominator = 2 * distance_between_elbow_and_wrist * distance_between_shoulder_and_elbow
    arccos_of_numerator_divided_by_denominator = math.acos(numerator*1.0 / denominator)
    return global_coordinate_4 * arccos_of_numerator_divided_by_denominator

### Function to calculate joint angle 1_virtual
def angle_of_joint_1_virtual(p26,flattened_rotation_matrix_0_to_1_zplane):
    cross_product_p26_and_rotation_matrix_0_to_1_zplane = np.cross(p26,flattened_rotation_matrix_0_to_1_zplane)
    flattened_cross_product_p26_and_rotation_matrix_0_to_1_zplane = np.ndarray.flatten(cross_product_p26_and_rotation_matrix_0_to_1_zplane)
    square_of_flattened_cross_product_p26_and_rotation_matrix_0_to_1_zplane= np.square(flattened_cross_product_p26_and_rotation_matrix_0_to_1_zplane)
    magnitude_p26_crossproduct_R01_zplane = math.sqrt(np.sum(square_of_flattened_cross_product_p26_and_rotation_matrix_0_to_1_zplane))
    if(magnitude_p26_crossproduct_R01_zplane > 0):
        p26_xplane =p26[0]
        p26_yplane =p26[1]
        theta_1_virtual=np.arctan2(p26_yplane, p26_xplane)
    elif(magnitude_p26_crossproduct_R01_zplane == 0):
        theta_1_virtual=0
    return theta_1_virtual


### Function to calculate the angle between shoulder-wrist vector P26 and shoulder-elbow vector P24
def angle_of_joint_2_virtual(square_of_magnitude_vector, magnitude_of_position_vector_2_to_6,
                             distance_between_shoulder_and_elbow, distance_between_elbow_and_wrist, global_coordinate_4,
                             p26):
    numerator = ((distance_between_shoulder_and_elbow ** 2) + (square_of_magnitude_vector) - (
                distance_between_elbow_and_wrist ** 2))
    denominator = 2 * (distance_between_shoulder_and_elbow) * magnitude_of_position_vector_2_to_6
    numerator_divided_by_denominator = numerator / denominator
    angle_of_phi = math.acos(numerator_divided_by_denominator)

    print("Φ-Angle between shoulder-wrist vector P26 and shoulder-elbow vector P24")
    print(angle_of_phi)

    p26_xplane = float(p26[0])
    p26_yplane = float(p26[1])
    p26_zplane = float(p26[2])

    square_of_p26_xplane = p26_xplane ** 2
    square_of_p26_yplane = p26_yplane ** 2

    sum_of_squares_of_p26_xplane_and_p26_yplane = square_of_p26_xplane + square_of_p26_yplane
    print("sum_of_squares_of_p26_xplane_and_p26_yplane: ")
    print(sum_of_squares_of_p26_xplane_and_p26_yplane)
    sqrt_sum_of_squares_of_p26_xplane_and_p26_yplane = math.sqrt(sum_of_squares_of_p26_xplane_and_p26_yplane)
    print("Square root of x_plane and y_plane: ")
    print(sqrt_sum_of_squares_of_p26_xplane_and_p26_yplane)
    first_term = np.arctan2(sqrt_sum_of_squares_of_p26_xplane_and_p26_yplane, p26_zplane)
    second_term = global_coordinate_4 * angle_of_phi
    angle_of_joint_2_virtual = first_term + second_term
    return angle_of_joint_2_virtual


### STEP 1: Calculate Position

base = np.array([[0, 0, 0.34]])
shoulder = np.array([[0, 0.4, 0]])
elbow = np.array([[0, 0, 0.4]])
wrist = np.array([[0, 0, 0.126]])
p02 = base.T
p24 = shoulder.T
p46 = elbow.T
p67 = wrist.T
print("P02: ")
print(p02)
print("P24: ")
print(p24)
print("P46: ")
print(p46)
print("P67: ")
print(p67)



### STEP 2: Calculate virtual elbow joint theta v4
dk_SixDPos_x=0
dk_SixDPos_y=0
dk_SixDPos_z=1.14
dk_SixDPos_a=0
dk_SixDPos_b=-0
dk_SixDPos_c=0

### Calculate rotation matrix
alpha = math.radians(dk_SixDPos_a)
beta = math.radians(dk_SixDPos_b)
gamma = math.radians(dk_SixDPos_c)

r11 = math.cos(beta) * math.cos(gamma);
r12 = math.sin(alpha) * math.sin(beta) * math.cos(gamma) - math.cos(alpha) * math.sin(gamma)
r13 = math.cos(alpha) * math.sin(beta) * math.cos(gamma) + math.sin(alpha) * math.sin(gamma)
r21 = math.cos(beta) * math.sin(gamma)
r22 = math.sin(alpha) * math.sin(beta) * math.sin(gamma) + math.cos(alpha) * math.cos(gamma)
r23 = math.cos(alpha) * math.sin(beta) * math.sin(gamma) - math.sin(alpha) * math.cos(gamma)
r31 = math.sin(beta)
r32 = math.sin(alpha) * math.cos(beta)
r33 = math.cos(alpha) * math.cos(beta)
print("################")
r07=np.array([[r11,r12,r13],[r21,r22,r23],[r31,r32,r33]])
print(r07)


### check r31 because the sign changed
###### changed -math.sin to math.sin to get the needed sign
#####
##

### p07 is the position coordinates x,y,z from total transformation matrix. Calculated from previous direct kinematics.
p07=np.array([[0],[0],[1.14]])
print(p07)

###STEP 2: Calculate p26=p07-p02-(R07.p67)
p26=p07-p02-(r07.dot(p67))

print("Position 2 to 6")
print(p26)

### global configuration gc(k) equal to theta 2,4,6 are 1, any other value below 0 is -1
gc4=1


### Calculation Θ4v=GC4.arccos(((||p26||^2)-(dse^2)-(dew^2))/2.dse.dew) ----> 3.2 Elbow Redundancy: eqn.4

flattened_p2to6 = np.ndarray.flatten(p26)
square_of_flattened_p2to6 = np.square(flattened_p2to6)
magnitude_of_position_vector_2_to_6 = math.sqrt(np.sum(square_of_flattened_p2to6))
distance_between_shoulder_and_elbow = 0.4
distance_between_elbow_and_wrist = 0.4
global_coordinate_4 = 1.0
square_of_magnitude_vector = magnitude_of_position_vector_2_to_6 ** 2

configuration_4_v= angle_of_joint_4_virtual(global_coordinate_4,square_of_magnitude_vector,distance_between_shoulder_and_elbow,distance_between_elbow_and_wrist)
configuration_4_v_degree=math.degrees(configuration_4_v)
print("Joint 4 virtual")
print(configuration_4_v)

### Calculation Θ_3_v. shoulder-elbow vector and wrist-elbow vector are aligned in the same xy-plane.
configuration_3_v = math.radians(0)
configuration_3_v_degree = math.degrees(0)
print("Joint 3 virtual")
print(configuration_3_v)

for i in range(0, 2):
    print(Transformation_matrix(theta[i], i))
    N = np.dot(N, Transformation_matrix(theta[i], i))

transform = N[0:4, 0:4]
print("Tranformation Matrix Product:")
print(transform)
rotation_matrix_0_to_1 = transform[0:3, 0:3]
print("Rotation matrix R01:")
print(rotation_matrix_0_to_1)
rotation_matrix_0_to_1_zplane = rotation_matrix_0_to_1[0:3, 2:3]
print("Rotation matrix R01,z:")
print(rotation_matrix_0_to_1_zplane)
flattened_rotation_matrix_0_to_1_zplane = np.ndarray.flatten(rotation_matrix_0_to_1_zplane)

### calculation Θ_1_v ----> 3.2 Elbow Redundancy: eqn.5
configuration_1_v = angle_of_joint_1_virtual(flattened_p2to6, flattened_rotation_matrix_0_to_1_zplane)
configuration_1_v_degree = math.degrees(configuration_1_v)
print("Joint 1 virtual")
print(configuration_1_v)

###Calculation of Θ_2_v and Φ- angle formed between the shoulder-wrist vector(P26)and the shoulder-elbow vector(P24)
configuration_2_v = angle_of_joint_2_virtual(square_of_magnitude_vector, magnitude_of_position_vector_2_to_6,
                                             distance_between_shoulder_and_elbow, distance_between_elbow_and_wrist,
                                             global_coordinate_4, p26)
configuration_2_v_degree = math.degrees(configuration_2_v)
print("Joint 2 virtual")
print(configuration_2_v)

### Calculation of Θ_0_v - base angle
configuration_0_v = math.radians(0)
configuration_0_v_degree = math.degrees(0)
print("Joint 0 virtual")
print(configuration_0_v)

### Calculate pose of virtual elbow from the base T02_virtual

theta_virtual = [configuration_0_v, configuration_1_v, configuration_2_v, configuration_3_v, configuration_4_v]

print(theta_virtual)
for i in theta_virtual:
    count = theta_virtual.index(i)
    print(Transformation_matrix_virtual(i, count))
    N = np.dot(N, Transformation_matrix_virtual(i, count))

transform_virtual = N[0:4, 0:4]
print("Tranformation Matrix Product:")
print(transform_virtual)

# K = np.array([[0, -k[2], k[1]],[k[2], 0, -k[0]],[-k[1], k[0], 0]])  # K in our case is 2P6  hat i.e cross product matrix for the unit vector 2P6 hat

k = np.array([[0, -0.64, 0],[0.64, 0, 0],[0, 0, 0]])  # Kx=0,Ky=0,Kz=0.64...these value obtained from p26
k_squared = np.matmul(k,k)
k_transposed = np.transpose(k)

### Equation (14)
phi = 0.5688889752311362   # Calculated from FKT...Equation (11)
I = np.eye(3)
# Rodrigues Rotation Formula
R0phi = I + np.sin(phi)*k + (1-np.cos(phi)) * np.matmul(k,k)
print("R0phi")
print(R0phi)

x =  np.arange(2, 11).reshape(3,3)
print(x)

### Need to find R03v ????
As = np.dot(k,x)   # Can it be just multiplication???...For mock up use 3x 3 matrix x instead of R03v
Bs = np.dot(-k_squared,x)
ktimesktransposed = np.matmul(k,k_transposed)
Cs = np.dot(ktimesktransposed,x)

R03 = As* np.sin(phi) + Bs * np.cos(phi) + Cs   # Real rotation matrix
print(R03)