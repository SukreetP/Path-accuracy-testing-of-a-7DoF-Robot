# -*- coding: utf-8 -*-
"""
Created on Sun Dec 13 10:23:14 2020

@author: Sukreet
"""


# -*- coding: utf-8 -*-
"""
Program to convert between Camera and robot(world) coordinate system.
In this method, Homogenous transfomation matrix is function of distance between origin of robot and particular point in camera
1.def camera_to_world() converts point in robot coordinates to camera cordinate system (point in camera cs is given)
2. def world_to_camera() does just the reverse for a point
3. Camera needs to always looks at one particular point (done by experimental setup) in robot(for us Origin of robot), 
 so the value for unit vector in y direction is [0,1,0] in robot cs and [0,-1,0] in camera CS
4. For orthonormal basis vector,  inverse of rotation matrix is same as it's transpose RR-1 = I 
"""
import numpy as np
import math as ma

#Input to be supplied convert from robot(world) coordinate system tocamera coordinates
# =============================================================================
# u = float(input("x coordinate of camera :-"))
# v = float(input("y coordinate of camera :-"))
# w = float(input("z coordinate of camera :-"))
# =============================================================================

u = 1500 # Dimension in millimeter
v = 0
w = 700



camera_coordinates = np.array([u,v,w]).reshape(1, 3)

# robot coordinates
x = float(input("x coordinate of robot :-"))
y = float(input("y coordinate of robot :-"))
z = float(input("z coordinate of robot :-"))
K = np.array([x,y,z]).reshape(1, 3)  
#print(K)
K_transpose = np.transpose(K)
#print(K_transpose)
w_new = 1/ma.sqrt(x**2 + y**2 + z**2)*K_transpose
#print(w_new)
v_new = np.array([0,-1,0]).reshape(3, 1)
#print(v_new)
trans = np.array([[np.cos(90),-np.sin(90),0],[np.sin(90),np.cos(90),0],[0,0,1]]) ## 90 degree rotation along z axis (We work in xz plane)
u_new = trans @ w_new # @ is matrix multiplication 
#print(u_new)


def camera_to_robot(w,u,v,K_transpose):
    TR = np.concatenate((w_new,u_new,v_new,K_transpose),axis = 1)
    newrow = np.array([0,0,0,1])
    TR_new = np.vstack([TR, newrow]) # np.vstack() stacks numpy array as row
    cs = np.array([u,v,w,1])     
    rs = TR_new @ cs
    print("\n camera to robot transformation \n",rs)

camera_to_robot(w,u,v,K_transpose)

#camera coordinates
cx = float(input("x coordinate of camera :-"))
cy = float(input("y coordinate of camera :-"))
cz = float(input("z coordinate of camera :-"))
cK = np.array([cx,cy,cz]).reshape(1, 3)  
#print(K)
cK_transpose = np.transpose(K)
#print(K_transpose)
z_new = 1/ma.sqrt(cx**2 + cy**2 + cz**2)*K_transpose
#print(w_new)
y_new = np.array([0,-1,0]).reshape(3, 1)
#print(v_new)
trans = np.array([[np.cos(90),-np.sin(90),0],[np.sin(90),np.cos(90),0],[0,0,1]]) ## 90 degree rotation along z axis (We work in xz plane)
x_new = trans @ z_new # @ is matrix multiplication 
#print(u_new)

def camera_to_point(cx,cy,cz,cK_transpose):
    TR = np.concatenate((z_new,x_new,y_new,cK_transpose),axis = 1)
    newrow = np.array([0,0,0,1])
    TR_new = np.vstack([TR, newrow]) # np.vstack() stacks numpy array as row
    cs = np.array([cx,cy,cz,1])     
    rs = TR_new @ cs
    print("\n camera to point transformation \n",rs)

camera_to_point(cz,cx,cy,cK_transpose)

