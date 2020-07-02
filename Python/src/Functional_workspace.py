# -*- coding: utf-8 -*-
"""
Created on Sun Jun 28 10:08:22 2020

@author: Sukreet
"""
import numpy as np
import math
import csv
from mpl_toolkits.mplot3d import Axes3D
import matplotlib.pyplot as plt

# Insertion of DH parameters
a1 = 0
a2 = 0
a3 = 0
a4 = 0
a5 = 0
a6 = 0
a7 = 0

alpha_1 = -np.pi/2
alpha_2 = np.pi/2
alpha_3 = np.pi/2
alpha_4 = -np.pi/2
alpha_5 = -np.pi/2
alpha_6 = np.pi/2
alpha_7 = 0

# dimensions are in m
d_1 = 0.34 #d_bs
d_2 = 0
d_3 = 0.4 #d_se
d_4 = 0
d_5 = 0.4 #d_ew
d_6 = 0
d_7 = 0.161 #d_wf

# Inserting joint limits in radians
j1_min = -2.96706; j1_max = 2.96706
j2_min = -2.0944;  j2_max = 2.0944
j3_min = -2.96706; j3_max = 2.96706
j4_min = -2.0944;  j4_max = 2.0944
j5_min = -2.96706; j5_max = 2.96706
j6_min = -2.0944;  j6_max = 2.0944
j7_min = -3.05433; j7_max = 3.05433

# Monte Carlo method of sample generation
N = 20000
j1 = j1_min + (j1_max-j1_min)*np.random.rand(N,1)
j2 = j2_min + (j2_max-j2_min)*np.random.rand(N,1)
j3 = j3_min + (j3_max-j3_min)*np.random.rand(N,1)
j4 = j4_min + (j4_max-j4_min)*np.random.rand(N,1)
j5 = j5_min + (j5_max-j5_min)*np.random.rand(N,1)
j6 = j6_min + (j6_max-j6_min)*np.random.rand(N,1)
j7 = j7_min + (j7_max-j7_min)*np.random.rand(N,1)



def transformation_matrix(a,b,c,d):
    matrix = np.array([[math.cos(d), -(math.sin(d)*math.cos(b)),
                                    math.sin(d)*math.sin(b), a*math.cos(b)],
                                   [math.sin(d), math.cos(d)*math.cos(b),
                                    -(math.cos(d)*math.sin(b)), a*math.sin(d)],
                                   [0, math.sin(b), math.cos(b), c],
                                   [0, 0, 0, 1]])
    return matrix

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
with open('working_coordinates.csv', 'w', newline='') as file:

    for i in range(1,N):
        
        A1 = transformation_matrix(a1,alpha_1,d_1,j1[i])
        A2 = transformation_matrix(a2,alpha_2,d_2,j2[i])
        A3 = transformation_matrix(a3,alpha_3,d_3,j3[i])
        A4 = transformation_matrix(a4,alpha_4,d_4,j4[i])
        A5 = transformation_matrix(a5,alpha_5,d_5,j5[i])
        A6 = transformation_matrix(a6,alpha_6,d_6,j6[i])
        A7 = transformation_matrix(a7,alpha_7,d_7,j7[i])
        matrix = A1 @ A2 @ A3 @ A4 @ A5 @ A6 @ A7
        x = matrix[0,3]
        y = matrix[1,3]
        z = matrix[2,3]
    
        points = [x,y,z]
        #print(points)
        writer = csv.writer(file)
        writer.writerow(points)
        ax.scatter(x,y,z, cmap = 'tab10', marker = 'o')
        
plt.show()
