'''
Input: x,y,z in csv file
Output: Plateau, peak and fall for two sucessive points
'''

import numpy as np
def eucledian(p1, p2):
    squared_dist = np.sum((p1-p2)**2, axis=0)
    dist = np.sqrt(squared_dist)
    print(round(dist,4))
    return dist

#Read CSV file as numpy array
a =np.genfromtxt('Robot_log_xyz.csv',delimiter=',')

j=0
m = len(a-1)
# print(type(m))


input =[]
for i in a:
    for j in range(len(i)):
    # print(i)
     
        p1 = a[j]
        p2= a[j+1]
        j = j +1 
        # eucledian(p1,p2)
        input.append([eucledian(p1,p2)])

# # Gradient for plateau

#Flatten list
input= [item for sublist in input for item in sublist]
# print(input)

def gradient(input):
    diff = np.diff(input)
    # print(diff)              
    gradient = np.sign(diff)      # retuns n-1 differences..first value will be skipped
    # print(gradient)               # positive==> (ascents), zero==> (plateau), or negative==> (descents).
    return gradient

plateau = list(gradient(input))

# Save as CSV
np.savetxt("Plateau.csv",plateau,delimiter =", ")
