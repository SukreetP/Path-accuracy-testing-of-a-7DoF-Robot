
def camera_robot_convertor():
    """Aplies R and t calculated from Kabsch Algorithm to B"""
    # B_transformed = np.array([t + c* R @ b for b in B]) 
    # B is camera points before transformation
    B_transformed = np.array([t + R @ b for b in B])   # Without scaling, c=1
    # print(B_transformed)

print("Camera to Robot conversion")
B_trans = camera_robot_convertor()

# print("Original robot points",A)


# print("Camera points Before transformation")
# print(B)
# # B after transformed to robot system
# B_t= np.array([[ 802.81903472, -435.31749964,  331.52523398],
#  [ 799.21944483,  428.58429497,  348.99294409],
#  [ 802.61807281, -436.20845064,  329.10087176],
#  [ 613.06988952, -507.61287241,  345.20433754],
#  [ 603.96450285, -478.02433078,  742.82809572],
#  [ 798.95805527,  430.3208585,   341.04251691]])

# # Both A and B_t are in Robot coordinate system
# rmse = np.linalg.norm(B_t-A) / len(A)
# print("RMSE:",rmse)
