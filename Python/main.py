import json
import sys
import time
import csv
from com import sim

# from src import inverse_kinematics

sim.simxFinish(-1)  # just in case, close all opened connections

clientID = sim.simxStart('127.0.0.1', 19999, True, True, 5000, 5)  # Connect to CoppeliaSim

if clientID != -1:  # check if connection established
    print ('Connected to remote API server')

else:
    print ('Connection Unsuccessful')
    sys.exit('Could not connect')

# below code gets the object handle for each joint
list_of_joints = ['LBR_iiwa_7_R800_joint1', 'LBR_iiwa_7_R800_joint2', 'LBR_iiwa_7_R800_joint3',
                  'LBR_iiwa_7_R800_joint4', \
                  'LBR_iiwa_7_R800_joint5', 'LBR_iiwa_7_R800_joint6', 'LBR_iiwa_7_R800_joint7']
iiwa7_handle_joint = []
errorCodeJoints = []

for j in range(7):
    iiwa7_handle_joint.append([])
    errorCodeJoints.append([])
    errorCodeJoints[j], iiwa7_handle_joint[j] = sim.simxGetObjectHandle(clientID, list_of_joints[j],
                                                                        sim.simx_opmode_blocking)

# below code gets the object handle for each link (bwtween the joints)
list_of_links = ['LBR_iiwa_7_R800_link1', 'LBR_iiwa_7_R800_link2', 'LBR_iiwa_7_R800_link3', 'LBR_iiwa_7_R800_link4', \
                 'LBR_iiwa_7_R800_link5', 'LBR_iiwa_7_R800_link6', 'LBR_iiwa_7_R800_link7', 'LBR_iiwa_7_R800_link8']
iiwa7_handle_link = []
errorCodeLinks = []

for j in range(7):
    iiwa7_handle_link.append([])
    errorCodeLinks.append([])
    errorCodeLinks[j], iiwa7_handle_link[j] = sim.simxGetObjectHandle(clientID, list_of_links[j],
                                                                      sim.simx_opmode_blocking)

targetAngles1 = [90, 90, 170, -90, 90, 90, 0]  # angles for target position 1
targetAngles2 = [-90, 90, 180, -90, 90, 90, 0]  # angles for target position 2
targetAngles3 = [30,-45,60,75,-20,95,-80] # angles for target position 3
# targetAngles4=[0,0,0,50,20,0.90]
targetPositions1 = json.dumps(targetAngles1)  # converts the angle arrays into strings
targetPositions2 = json.dumps(targetAngles2)
targetPositions3 = json.dumps(targetAngles3)
# targetPositions4=json.dumps(targetAngles4)


# below code sends the strings as signals to coppeliasim
returnErrorSetString1 = sim.simxSetStringSignal(clientID, 'targetPositions1', targetPositions1, sim.simx_opmode_oneshot)
returnErrorSetString2 = sim.simxSetStringSignal(clientID, 'targetPositions2', targetPositions2, sim.simx_opmode_oneshot)
returnErrorSetString3 = sim.simxSetStringSignal(clientID, 'targetPositions3', targetPositions3, sim.simx_opmode_oneshot)
# returnErrorSetString4= sim.simxSetStringSignal(clientID, 'targetPositions4', targetPositions3, sim.simx_opmode_oneshot)


startTime = time.time()  # to start tracking time for the while loop

sim.simxGetObjectPosition(clientID, iiwa7_handle_joint[6], -1,
                          sim.simx_opmode_streaming)  # Initialize position streaming for joint 0
sim.simxGetObjectOrientation(clientID, iiwa7_handle_joint[6], -1,
                             sim.simx_opmode_streaming)  # Initialize orientation streaming for joint 0
# note: replace 0 with the joint# which needs to be tracked
while time.time() - startTime < 12:  # while loop runs for the next 12 seconds, because the built-in simulation in scene file runs for that long if dt=10ms is selected in coppeliasim
    returnCode0, position = sim.simxGetObjectPosition(clientID, iiwa7_handle_joint[6], -1,
                                                      sim.simx_opmode_buffer)  # get position (x,y,z) for joint 0
    returnCode1, eulerAngles = sim.simxGetObjectOrientation(clientID, iiwa7_handle_joint[6], -1,
                                                            sim.simx_opmode_buffer)  # get eulerAngles (alpha,beta,gamma) for joint 0
    if returnCode0 == sim.simx_return_ok:  # After initialization of streaming, it will take a few ms before the first value arrives, so check the return code
        if returnCode1 == sim.simx_return_ok:  # check return code for orienatation as well
            print ('object position: ', position, '  object orientation: ', eulerAngles)
    time.sleep(0.010)
pos_field = ["x", "y", "z"]
euler_field = ["alpha", "beta", "gamma"]
filename = "test_configuration.csv"
with open(filename, 'w') as csvfile:
    csvwriter = csv.writer(csvfile)
    csvwriter.writerow(pos_field)
    csvwriter.writerow(position)
    csvwriter.writerow(euler_field)
    csvwriter.writerow(eulerAngles)