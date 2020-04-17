# -*- coding: utf-8 -*-
"""
Created on Mon Apr  6 22:11:24 2020

@author: danish
"""

import sim
import sys
import math
import time

sim.simxFinish(-1) # just in case, close all opened connections

clientID=sim.simxStart('127.0.0.1',19999,True,True,5000,5) # Connect to CoppeliaSim

if clientID!=-1: # check if connection established
    print ('Connected to remote API server')

else:
    print ('Connection Unsuccessful')
    sys.exit('Could not connect')
    

#below code gets the object handle for each joint
list_of_joints = ['LBR_iiwa_7_R800_joint1', 'LBR_iiwa_7_R800_joint2', 'LBR_iiwa_7_R800_joint3', 'LBR_iiwa_7_R800_joint4',\
                  'LBR_iiwa_7_R800_joint5', 'LBR_iiwa_7_R800_joint6', 'LBR_iiwa_7_R800_joint7']
iiwa7_handle_joint=[]
errorCodeJoints=[]

for j in range(7): 
   iiwa7_handle_joint.append([])
   errorCodeJoints.append([])
   errorCodeJoints[j],iiwa7_handle_joint[j]=sim.simxGetObjectHandle(clientID,list_of_joints[j],sim.simx_opmode_blocking)
   
 
#below code gets the object handle for each link (bwtween the joints)
list_of_links = ['LBR_iiwa_7_R800_link1', 'LBR_iiwa_7_R800_link2', 'LBR_iiwa_7_R800_link3', 'LBR_iiwa_7_R800_link4',\
                  'LBR_iiwa_7_R800_link5', 'LBR_iiwa_7_R800_link6', 'LBR_iiwa_7_R800_link7', 'LBR_iiwa_7_R800_link8']
iiwa7_handle_link=[]
errorCodeLinks=[]

for j in range(7):
   iiwa7_handle_link.append([])
   errorCodeLinks.append([])
   errorCodeLinks[j],iiwa7_handle_link[j]=sim.simxGetObjectHandle(clientID,list_of_links[j],sim.simx_opmode_blocking)
   
#tip=[]
#tip=sim.simxGetObjectHandle(clientID,'LBR_iiwa_7_R800_tip',sim.simx_opmode_blocking)
#sim.getObjectHandle("LBR_iiwa_7_R800_tip")

#position1=sim.simxGetJointPosition(clientID,iiwa7_handle_joint[1],sim.simx_opmode_streaming)
#position2=sim.simxGetJointPosition(clientID,iiwa7_handle_joint[1],sim.simx_opmode_streaming)

startTime=time.time() #to start tracking time for the while loop

#sim.simxGetJointPosition(clientID,18,sim.simx_opmode_streaming) # Initialize streaming

sim.simxGetObjectPosition(clientID,iiwa7_handle_joint[0],-1,sim.simx_opmode_streaming) # Initialize position streaming for joint 0
sim.simxGetObjectOrientation(clientID,iiwa7_handle_joint[0],-1,sim.simx_opmode_streaming) # Initialize orientation streaming for joint 0
# note: replace 0 with the joint# which needs to be tracked
while time.time()-startTime < 12: #while loop runs for the next 12 seconds, because the built-in simulation in scene file runs for that long if dt=10ms is selected in coppeliasim
    returnCode0,position=sim.simxGetObjectPosition(clientID,iiwa7_handle_joint[0],-1,sim.simx_opmode_buffer) #get position (x,y,z) for joint 0
    returnCode1,eulerAngles=sim.simxGetObjectOrientation(clientID,iiwa7_handle_joint[0],-1,sim.simx_opmode_buffer) #get eulerAngles (alpha,beta,gamma) for joint 0
    if returnCode0==sim.simx_return_ok: # After initialization of streaming, it will take a few ms before the first value arrives, so check the return code
        if returnCode1==sim.simx_return_ok: # check return code for orienatation as well
            print ('object position: ',position,'  object orientation: ',eulerAngles) 
    time.sleep(0.005)