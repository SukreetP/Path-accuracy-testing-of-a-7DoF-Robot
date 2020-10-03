# -*- coding: utf-8 -*-
"""
Created on Fri Jun  5 21:17:32 2020

@author: Sukreet
"""

import numpy as np
import random
import math

n = 800
radius = 800

for x in range(1,n):
    cartesian_points = np.array([0,0,0])
    
    x = random.uniform(-800,0)
    y = random.uniform(0,n)
    z = random.uniform(0,n)
    
    #Centre of the sphere
    cx = 0.0
    cy = 0.0
    cz = 0.0
    
    alpha = random.uniform(0,1)
    beta = random.uniform(0,1)
    gamma = random.uniform(0,1)
    
    cartesian_points= np.array([x,y,z])
    
    angles = np.array([alpha,beta,gamma])
    
    configuration_set = np.array([x,y,z,alpha,beta,gamma])
    
    x_cor = cartesian_points[0]
    y_cor = cartesian_points[1]
    z_cor = cartesian_points[2]
    
    #calculates distance between center and given point using sphere formula 
    #Whether a point lies inside a sphere or not, depends upon its distance from the centre.
    #suppose a point (x, y, z) is inside the sphere with center (cx, cy, cz) and radius r if
    #( x-cx ) ^2 + (y-cy) ^2 + (z-cz) ^ 2 < r^2
    #lies on the sphere with center if 
    #( x-cx ) ^2 + (y-cy) ^2 + (z-cz) ^ 2 = r^2 
    #is outside the sphere with center if
    #( x-cx ) ^2 + (y-cy) ^2 + (z-cz) ^ 2 > r^2
    
    x1 = math.pow((x_cor-cx), 2)
    y1 = math.pow((y_cor-cy), 2) 
    z1 = math.pow((z_cor-cz), 2)
    
    result = x1 + y1 + z1
    
    #distance between centre and point is less than radius or distance between centre and point is equal to radius
    if result < (radius**2) or result == (radius**2):
        print("Point is inside or on the sphere",cartesian_points)
        
    #distance btw centre and point is greater than radius
    else: 
        print("Point is outside the sphere", cartesian_points)
