import random
import math
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import axes3d
import numpy as np

x = []
y = []
z = []

for n in np.arange(260,800,10):
    for phi in np.arange(0,math.pi,(0.05*math.pi/180)):
        theta_1 = random.uniform(0,math.pi/2)
        x.append(n*(np.sin(phi))*(np.cos(theta_1)))
        y.append(n*(np.sin(phi))*(np.sin(theta_1)))
        z.append(n*(np.cos(phi)))
        #theta_2 = random.uniform(math.pi*270/180,2*math.pi)
        #x.append(n * np.sin(phi) * (np.cos(theta_2)))
        #y.append(n * np.sin(phi) * (np.sin(theta_2)))
        #z.append(n * np.cos(phi))

X = np.array(x)
X = X.astype(np.float)
Y = np.array(y)
Y = Y.astype(np.float)
Z = np.array(z)
Z = Z.astype(np.float)

#ax = plt.axes(projection='3d')
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
#ax.plot_trisurf(X, Y, Z, color='white', edgecolors='grey', alpha=0.9)
ax.scatter3D(X, Y, Z, c='grey')
plt.show()


