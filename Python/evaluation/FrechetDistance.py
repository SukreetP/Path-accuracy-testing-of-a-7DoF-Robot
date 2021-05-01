import numpy as np
from scipy.spatial.distance import euclidean


# For comapring two points 
#P= [[1,1,1]]   # x,y,z of robot
#Q= [[1,1,1]]    # x,y,z of camera


#For Comapring two line
P = [[1,1,1],[1,1,1]]     # x,y,z of robot
Q = [[1,1,1],[1,1,1]]   # x,y,z of camera



p_length = len(P)
q_length = len(Q)


# Filling and replicating matrix
distance_matrix = np.ones((p_length, q_length)) * -1

# fill the first value with the distance between 
# the first two points in P and Q
distance_matrix[0, 0] = euclidean(P[0], Q[0])

# load the first column and first row with distances (memorize)
for i in range(1, p_length):
    distance_matrix[i, 0] = max(distance_matrix[i-1, 0], euclidean(P[i], Q[0]))

for j in range(1, q_length):
    distance_matrix[0, j] = max(distance_matrix[0, j-1], euclidean(P[0], Q[j]))

for i in range(1, p_length):
        for j in range(1, q_length):
            distance_matrix[i, j] = max(min(distance_matrix[i-1, j], distance_matrix[i, j-1], distance_matrix[i-1, j-1]),
                           euclidean(P[i], Q[j]))
            
print("Frechet distance: ", distance_matrix[p_length-1, q_length-1]) 
