# -*- coding: utf-8 -*-
"""Positioanl error--Frechet Distance
"""

import numpy as np
from scipy.spatial.distance import euclidean
 
def frechet_distance(P,Q):
 
    p_length = len(P)
    q_length = len(Q)
 
    # Filling and replicating matrix
    distance_matrix = np.ones((p_length, q_length)) * -1
 
    # fill the first value with the distance between 
    # the first two points in P and Q
    distance_matrix[0, 0] = euclidean(P[0], Q[0])
 
    # load the first column and first row with distances (memorize)
    for i in range(1, p_length):
       distance_matrix[i, 0] = max(distance_matrix[i-1, 0], euclidean(P[i], Q[0]))
 
    for j in range(1, q_length):
     distance_matrix[0, j] = max(distance_matrix[0, j-1], euclidean(P[0], Q[j]))
 
    for i in range(1, p_length):
           for j in range(1, q_length):
                distance_matrix[i, j] = max(min(distance_matrix[i-1, j], distance_matrix[i, j-1], distance_matrix[i-1, j-1]),
                               euclidean(P[i], Q[j]))
            
    # print("Frechet distance: ", distance_matrix[p_length-1, q_length-1]) 
    return distance_matrix[p_length-1, q_length-1]
    ########################################################################
 
# TEST EXAMPLE
# For comapring two points 
#As list
#P= [[1,1,1]]   # x,y,z of robot
#Q= [[1,1,1]]    # x,y,z of camera
# print("Frechet distance:",frechet_distance(P,Q))
 
 
#For Comapring two line
# Can be integer or float
# P = [[1.09,2,1],[1,1.077,1]]     # x,y,z of robot
# Q = [[1,1,2.04],[1.05,1,1]]   # x,y,z of camera
 
# As tuple
# P = [(1,2,1),(1,1,1)]     # x,y,z of robot
# Q = [(1,1,2),(1,1,1)]   # x,y,z of camera
 
# print("Frechet distance:",frechet_distance(P,Q))
 
###########################
 
# READING FROM LOG FILE
#Robot log
import csv
filename = 'Robot_cartesian .csv'      # GIVE ROBOT FILE HERE
with open(filename, newline='') as f:
        #reads csv into a list of lists
        # my_list = list(list(x) for x in csv.reader(f, delimiter=',')) 
        robot_list = [list(map(float,x)) for x in csv.reader(f, delimiter=',')]
 
print(robot_list)
# P= robot_list       # 10,299 points
 
 
#Camera log
# filename = 'Camera_cartesian.csv'      # # GIVE CAMERA FILE HERE
filename='mock_camera .csv'      # 25 points
with open(filename, newline='') as f:
        #reads csv into a list of lists
        # my_list = list(list(x) for x in csv.reader(f, delimiter=',')) 
        camera_list = [list(map(float,x)) for x in csv.reader(f, delimiter=',')]
 
print(camera_list)
# Q= camera_list
 
# Function call
print("Frechet distance reading csv file:",frechet_distance(robot_list,camera_list))

"""# ORIENTATION ERROR // INPUT IS ABC

# Creating rotation matrix
"""

import numpy as np
import csv
import math
def rotation_matrix(*value):
    '''Reads CSV file with alpha,beta and gamma in degrees
       Returns: Rotation matrix for each row'''
    
    alpha = float(value[0])
    alpha = alpha * math.pi/ 180;
    beta = float(value[1])
    beta = beta * math.pi/ 180;
    gamma = float(value[2])
    amma = gamma * math.pi / 180;
    
  # Rotation matrix

    r11 = math.cos(beta) * math.cos(gamma);
    r12 = math.sin(alpha) * math.sin(beta) * math.cos(gamma) - math.cos(alpha) * math.sin(gamma);
    r13 = math.cos(alpha) * math.sin(beta) * math.cos(gamma) + math.sin(alpha) * math.sin(gamma);
    r21 = math.cos(beta) * math.sin(gamma);
    r22 = math.sin(alpha) * math.sin(beta) * math.sin(gamma) + math.cos(alpha) * math.cos(gamma);
    r23 = math.cos(alpha) * math.sin(beta) * math.sin(gamma) - math.sin(alpha) * math.cos(gamma);
    r31 = -math.sin(beta);
    r32 = math.sin(alpha) * math.cos(beta);
    r33 = math.cos(alpha) * math.cos(beta);
    rot_matrix = np.array([[r11,r12,r13],
                           [r21,r22,r23], 
                           [r31,r32,r33]])
    # print(rotation_matrix)

    return rot_matrix;

a =[]

with open('Robot_cartesian .csv', newline='') as csvfile:
    txt = csv.reader(csvfile, delimiter=',')
    for value in txt:
        # print(value)
        a.append(rotation_matrix(*value))
        # print(type(a))
        # np.savetxt("Rotation_Matrix.csv",a, delimiter=",")
        # print(rotation_matrix(*value))

rot_robot=a
# print('rotation matrix for robot:',rot_robot)
# Saving as CSV
rot=a
# with open("Rotation_Matrix1.csv", "w", newline="") as f:
   
#     # writer = csv.writer(f,delimiter=',')
#     writer = csv.writer(f)
#     writer.writerows(rot)

#For camera

b =[]
## GIVE CAMERA FILE HERE
with open('Robot_cartesian .csv', newline='') as csvfile:       
    txt = csv.reader(csvfile, delimiter=',')
    for value in txt:
        # print(value)
        b.append(rotation_matrix(*value))
        # print(type(a))
        # np.savetxt("Rotation_Matrix.csv",a, delimiter=",")
        # print(rotation_matrix(*value))

rot_camera=b
# print('rotation matrix of camera:',rot_camera)
# Saving as CSV
# rot=b
# with open("Rotation_Matrix1.csv", "w", newline="") as f:
   
#     # writer = csv.writer(f,delimiter=',')
#     writer = csv.writer(f)
#     writer.writerows(rot)

#READ ROTATION MATRIX AND CALCULATE OREINTATION ERROR
def oreintation_error(R):
    '''Input: R = Rrobot.T *  Rcamera'''
    
    t = np.trace(R)
    a = (t-1)/2
    theta = math.acos(a)
    return  (theta)

# TEST EXAMPLE
# r1 =rot_robot[1]  
# r2 =rot_camera[20]
# Rotation matrix for Robot
# R1 = np.eye(3)
# # Rotation matrix for Camera
# R2= np.random.random((3, 3))

# Function call
for i, j in zip(rot_robot, rot_camera):
    #  print(i)
   #  print(i.T)    # Transpose robot Rotation
    #  print(j)
     print(oreintation_error(i.T@j))

