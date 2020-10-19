import csv
import math
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import axes3d
import numpy as np
from src.kinematics.inverse_kinematics import InverseKinematics
import src.transformations as tf
import time
start = time.process_time()
print(start)

#TODO: check points are with in the trapezoid volume
# https://math.stackexchange.com/questions/799783/slope-of-a-line-in-3d-coordinate-system
#Plan of action : DO a clockwise rotation along x axis and
# then a clockwise rotation along z axis.
# Approximate Translation along y axis in negative direction

#Below are lists for storing x,y,z,a,b,c
x = []
y = []
z = []
alpha = []
beta = []
gamma = []
configuration_list = np.zeros([1,14])

# Using spherical coordinate system to generate points.
#
# n is the distance from the origin
# phi is the angle made with z axis
# theta is the angle made with x axis
for n in np.arange(260,800,100):
    for phi in np.arange(0,math.pi/2,(5*math.pi/180)):
        for theta_1 in np.arange (0,math.pi/2,5*math.pi/180):
            x.append(n*(np.sin(phi))*(np.cos(theta_1)))
            y.append(n*(np.sin(phi))*(np.sin(theta_1)))
            z.append(n*(np.cos(phi)))
            euler = tf.rot2euler(tf.lookat(np.array([x[-1],y[-1],z[-1]]), np.array([2800, 0, 1000]), np.array([0, 1, 0])))
            alpha.append(euler[0])
            beta.append(euler[1])
            gamma.append(euler[2])
        for theta_2 in np.arange(math.pi*270/180,2*math.pi,5*math.pi/180):
            x.append(n * np.sin(phi) * (np.cos(theta_2)))
            y.append(n * np.sin(phi) * (np.sin(theta_2)))
            z.append(n * np.cos(phi))
            euler = tf.rot2euler(
                tf.lookat(np.array([x[-1], y[-1], z[-1]]), np.array([2800, 0, 1000]), np.array([0, 1, 0])))
            alpha.append(euler[0])
            beta.append(euler[1])
            gamma.append(euler[2])

X = np.array(x); X = X.astype(np.float)
Y = np.array(y); Y = Y.astype(np.float)
Z = np.array(z); Z = Z.astype(np.float)
Alpha = np.array(alpha,np.float)
Beta = np.array(beta,np.float)
Gamma = np.array(gamma,np.float)


cartesian_SixDpos = np.column_stack((X,Y,Z,Alpha,Beta,Gamma))

# A view of generated points
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
ax.scatter3D(X, Y, Z, c='grey')
plt.show()


# Implement the look up function for each point and store it in a configuration list

for x_1,y_1,z_1,a,b,c in cartesian_SixDpos:
    conf = InverseKinematics(x_1,y_1,z_1,a,b,c,[1,1,1],0)
    configuration_list = np.vstack((configuration_list,conf.inverseKinematics()))

with open('joint.csv', 'w', newline='') as csvfile:
    print("Created a file and writing the data")
    config_writer = csv.writer(csvfile, delimiter=',',
                            quotechar='|', quoting=csv.QUOTE_MINIMAL)
    config_writer.writerows([["X", "Y", "Z","Alpha", "Beta", "Gamma","PSI", "A1", "A2","A3", "A4", "A5","A6", "A7"]])
    config_writer.writerows(configuration_list[1:])
    print("Finished writing")

print((time.process_time()-start))
