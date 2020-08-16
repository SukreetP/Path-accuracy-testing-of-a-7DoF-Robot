# -*- coding: utf-8 -*-
"""
Created on Sun Aug 16 09:41:51 2020

@author: Sukreet
"""

from inverse_kinematics import InverseKinematics
import random

N = 1000
#positional coordinates x, y, z
x_min = -700 
x_max = 700
y_min = -700
y_max = 700
z_min = 0 
z_max = 700

#Euler angles
a_min = -1
a_max = 1
b_min = -1
b_max = 1
g_min = 0
g_max =1

#theta values in radians
j1_min = -2.96706; j1_max = 2.96706
j2_min = -2.0944;  j2_max = 2.0944
j3_min = -2.96706; j3_max = 2.96706
j4_min = -2.0944;  j4_max = 2.0944
j5_min = -2.96706; j5_max = 2.96706
j6_min = -2.0944;  j6_max = 2.0944
j7_min = -3.05433; j7_max = 3.05433


for i in range(0,N):
    x = x_min + (x_max-x_min)*random.random()
    y = y_min + (y_max-y_min)*random.random()
    z = z_min + (z_max-z_min)*random.random()
    alpha = a_min + (a_max-a_min)*random.random()
    beta = b_min + (b_max-b_min)*random.random()
    gamma = g_min + (g_max-g_min)*random.random()
    points = [x ,y, z, alpha , beta , gamma]
    #print(points)
    
    #GC values
    l = [-1,1]
    GC2 = random.choice(l)
    GC4 = random.choice(l)
    GC6 = random.choice(l)
    gc = [GC2 ,GC4 ,GC6]
    #print(gc)
    
    #Psi_value
    r = [90,0,-90]
    Psi = random.choice(r)
    #print(Psi)
    
    j_1 = random.uniform(j1_min,j1_max)
    j_2 = random.uniform(j2_min,j2_max)
    j_3 = random.uniform(j3_min,j3_max)
    j_4 = random.uniform(j4_min,j4_max)
    j_5 = random.uniform(j5_min,j5_max)
    j_6 = random.uniform(j6_min,j6_max)
    j_7 = random.uniform(j7_min,j7_max)
    theta = [j_1 , j_2 , j_3 , j_4 , j_5 , j_6 , j_7]
   #print(theta)

    d = InverseKinematics(x,y,z,alpha,beta,gamma,gc,theta,Psi)
    result = d.inverseKinematics()
    
