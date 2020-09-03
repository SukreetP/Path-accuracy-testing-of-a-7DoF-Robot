# -*- coding: utf-8 -*-
"""
Created on Wed Sep  2 15:56:26 2020

@author: Sukreet
"""
import numpy as np
import random

N = 100

#Vetrices of the trapezoid according to given measurements and units are in mm
P1 = np.array([0,0,0])
P2 = np.array([521,0,0])
P3 = np.array([-521,-521,0])
P4 = np.array([0,-521,0])
P5 = np.array([1757,1757,5648])
P6 = np.array([-1757,1757,5648])
P7 = np.array([-1757,-1757,5648])
P8 = np.array([1757,-1757,5648])

#Calculating vectors between edges
u = np.cross((P3-P7),(P3-P4))
v = np.cross((P3-P2),(P3-P7))
w = np.cross((P3-P2),(P3-P4))


for i in range(0,N):
    points = np.array([0,0,0])
    
    #points according to robot workspace
    x = random.uniform(-1266,1266)
    y = random.uniform(-1266,1266)
    z = random.uniform(0,1266)
    points = np.array([x,y,z])
    

    if (np.dot(u,P3) < np.dot(u,points) < np.dot(u,P2)) and (np.dot(v,P3) < np.dot(v,points) < np.dot(v,P4)) and (np.dot(w,P3) < np.dot(w,points) < np.dot(w,P7)):
        print("points inside FOV",points)
    else:
        print("out of view",points)