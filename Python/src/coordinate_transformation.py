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

u = 1500  # Dimension in millimeter
v = 0
w = 300


camera_coordinates = np.array([u,v,w]).reshape(1, 3)

# World coordinates
x = float(input("x coordinate of robot :-"))
y = 0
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


def camera_to_world(w,u,v,K_transpose):
    TR = np.concatenate((w_new,u_new,v_new,K_transpose),axis = 1)
    newrow = np.array([0,0,0,1])
    TR_new = np.vstack([TR, newrow]) # np.vstack() stacks numpy array as row
    cs = np.array([u,v,w,1])     
    rs = TR_new @ cs
    print("camera to world transformation \n",rs)

camera_to_world(w,u,v,K_transpose)

def world_to_camera(x,y,z,K_transpose):
    m = np.array([[1,0,0],[0,1,0],[0,0,1],[0,0,0]])
    K_new = np.vstack([K_transpose,1])
    t_inverse =  np.concatenate(((m,K_new)),axis = 1)
    newrow = np.array([0,0,0]).reshape(3, 1)
    n = np.concatenate((u_new,v_new,w_new,newrow),axis = 1)
    newrow = np.array([0,0,0,1])
    R_Transpose = np.vstack([n, newrow])
    T_cam = R_Transpose @ t_inverse   
    rs = np.array([z,y,z,1])   
    cs = T_cam @ rs
    print("world to camera transformation \n",cs)    
    
world_to_camera(x, y, z, K_transpose)
