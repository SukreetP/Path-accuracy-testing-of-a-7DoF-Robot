# -*- coding: utf-8 -*-
"""
Created on Thu Nov 19 20:25:41 2020

@author: Sukreet
"""
import matplotlib.pyplot as plt
import numpy as np
from scipy import interpolate
from inverse_kinematics import InverseKinematics
import csv


# =============================================================================
# with open('joint.csv', 'r') as file:
#     joint_space = list(csv.reader(file))
#     for row in joint_space:
#         #print(row)      
# =============================================================================
#with same orientation [2.918113472	1.320721193	2.924846084]
x = np.asarray([475.0985649,488.3617937])   #z is same for all points 424.2398224
y = np.asarray([172.921736,130.8561482]) #z is same for all points 424.2398224
x_1 = np.flip(x)
y_1 = np.flip(y)
f = interpolate.interp1d(x, y)
f_1 = interpolate.interp1d(y_1, x_1)
z = 424.2398224
configuration_list = np.zeros([1,14])
configuration_list_2 = np.zeros([1,14])

#interpolation on x_axis
for xnew in np.arange(476.0,487.0,0.52):
     ynew = np.interp(xnew, x, y)
     points = [xnew,ynew,z]
     #print(points,'\n')
     
     plot1 = plt.figure(1)
     plt.plot(x, y, "og-", xnew, ynew, "or")
     
     cartesian_SixDpos = np.column_stack((xnew,ynew,z,2.918113472,1.320721193,2.924846084))
     conf = InverseKinematics(xnew,ynew,z,2.918113472,1.320721193,2.924846084,[1,1,1],0)
     configuration_list = np.vstack((configuration_list,conf.inverseKinematics()))
    
        

#interpolation of y_axis    
for y_new in np.arange(131.0,171.0,0.52):
     x_new = np.interp(y_new, y_1,x_1)
     npoints = [x_new,y_new,z]
     #print(npoints)
     
     plot2 = plt.figure(2)
     plt.plot(x_1, y_1, "og-", x_new, y_new, "or")
     
     cartesian_SixDpos_1 = np.column_stack((x_new,y_new,z,2.918113472,1.320721193,2.924846084))
     conf_1 = InverseKinematics(x_new,y_new,z,2.918113472,1.320721193,2.924846084,[1,1,1],0)
     configuration_list = np.vstack((configuration_list,conf_1.inverseKinematics()))
     
with open('lin_points_with_x.csv', 'w', newline='') as csvfile:
    print("Created a file and writing the data")
    config_writer = csv.writer(csvfile, delimiter=',',
                            quotechar='|', quoting=csv.QUOTE_MINIMAL)
    config_writer.writerows([["X", "Y", "Z","Alpha", "Beta", "Gamma","PSI", "A1", "A2","A3", "A4", "A5","A6", "A7"]])
    config_writer.writerows(configuration_list[1:])
    
with open('lin_points_with_y.csv', 'w', newline='') as csvfile:
    print("Created a file and writing the data")
    config_writer = csv.writer(csvfile, delimiter=',',
                            quotechar='|', quoting=csv.QUOTE_MINIMAL)
    config_writer.writerows([["X", "Y", "Z","Alpha", "Beta", "Gamma","PSI", "A1", "A2","A3", "A4", "A5","A6", "A7"]])
    config_writer.writerows(configuration_list_2[1:])  
