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
   errorCodeLinks[j],iiwa7_handle_link[j]=sim.simxGetObjectHandle(clientID,list_of_links[j],sim.simx_opmode_blocking)

#tip=[]
#tip=sim.simxGetObjectHandle(clientID,'LBR_iiwa_7_R800_tip',sim.simx_opmode_blocking)
#sim.getObjectHandle("LBR_iiwa_7_R800_tip")

#position1=sim.simxGetJointPosition(clientID,iiwa7_handle_joint[1],sim.simx_opmode_streaming)
#position2=sim.simxGetJointPosition(clientID,iiwa7_handle_joint[1],sim.simx_opmode_streaming)

startTime=time.time() #to start tracking time for the while loop

#sim.simxGetJointPosition(clientID,18,sim.simx_opmode_streaming) # Initialize streaming
sim.simxGetObjectPosition(clientID,iiwa7_handle_joint[0],-1,sim.simx_opmode_streaming)
sim.simxGetObjectOrientation(clientID,iiwa7_handle_joint[0],-1,sim.simx_opmode_streaming) 

while time.time()-startTime < 12: 
    returnCode0,position=sim.simxGetObjectPosition(clientID,iiwa7_handle_joint[0],-1,sim.simx_opmode_buffer) 
    returnCode1,eulerAngles=sim.simxGetObjectOrientation(clientID,iiwa7_handle_joint[0],-1,sim.simx_opmode_buffer) 
    if returnCode0==sim.simx_return_ok:
        if returnCode1==sim.simx_return_ok: 
            print ('from 0 to 1')
            print ('object position: ',position,'  object orientation: ',eulerAngles) 
    time.sleep(0.005) 
    
startTime=time.time()

sim.simxGetObjectPosition(clientID,iiwa7_handle_joint[1],-1,sim.simx_opmode_streaming)
sim.simxGetObjectOrientation(clientID,iiwa7_handle_joint[1],-1,sim.simx_opmode_streaming)

while time.time()-startTime < 12:  
    returnCode1,position=sim.simxGetObjectPosition(clientID,iiwa7_handle_joint[1],-1,sim.simx_opmode_buffer)
    returnCode2,eulerAngles=sim.simxGetObjectOrientation(clientID,iiwa7_handle_joint[1],-1,sim.simx_opmode_buffer)
    if returnCode1==sim.simx_return_ok:
        if returnCode2==sim.simx_return_ok: 
            print ('from 1 to 2')
            print ('object position: ',position,'  object orientation: ',eulerAngles) 
    time.sleep(0.005)
    
startTime=time.time()

sim.simxGetObjectPosition(clientID,iiwa7_handle_joint[2],-1,sim.simx_opmode_streaming)
sim.simxGetObjectOrientation(clientID,iiwa7_handle_joint[2],-1,sim.simx_opmode_streaming)

while time.time()-startTime < 12:  
    returnCode2,position=sim.simxGetObjectPosition(clientID,iiwa7_handle_joint[2],-1,sim.simx_opmode_buffer)
    returnCode3,eulerAngles=sim.simxGetObjectOrientation(clientID,iiwa7_handle_joint[2],-1,sim.simx_opmode_buffer)
    if returnCode2==sim.simx_return_ok:
        if returnCode3==sim.simx_return_ok: 
            print ('from 2 to 3')
            print ('object position: ',position,'  object orientation: ',eulerAngles) 
    time.sleep(0.005)

startTime=time.time()

sim.simxGetObjectPosition(clientID,iiwa7_handle_joint[3],-1,sim.simx_opmode_streaming)
sim.simxGetObjectOrientation(clientID,iiwa7_handle_joint[3],-1,sim.simx_opmode_streaming)

while time.time()-startTime < 12:  
    returnCode3,position=sim.simxGetObjectPosition(clientID,iiwa7_handle_joint[3],-1,sim.simx_opmode_buffer)
    returnCode4,eulerAngles=sim.simxGetObjectOrientation(clientID,iiwa7_handle_joint[3],-1,sim.simx_opmode_buffer)
    if returnCode3==sim.simx_return_ok:
        if returnCode4==sim.simx_return_ok: 
            print ('from 3 to 4')
            print ('object position: ',position,'  object orientation: ',eulerAngles) 
    time.sleep(0.005)

startTime=time.time()

sim.simxGetObjectPosition(clientID,iiwa7_handle_joint[4],-1,sim.simx_opmode_streaming)
sim.simxGetObjectOrientation(clientID,iiwa7_handle_joint[4],-1,sim.simx_opmode_streaming)

while time.time()-startTime < 12:  
    returnCode4,position=sim.simxGetObjectPosition(clientID,iiwa7_handle_joint[4],-1,sim.simx_opmode_buffer)
    returnCode5,eulerAngles=sim.simxGetObjectOrientation(clientID,iiwa7_handle_joint[4],-1,sim.simx_opmode_buffer)
    if returnCode4==sim.simx_return_ok:
        if returnCode5==sim.simx_return_ok: 
            print ('from 4 to 5')
            print ('object position: ',position,'  object orientation: ',eulerAngles) 
    time.sleep(0.005)

startTime=time.time()

sim.simxGetObjectPosition(clientID,iiwa7_handle_joint[5],-1,sim.simx_opmode_streaming)
sim.simxGetObjectOrientation(clientID,iiwa7_handle_joint[5],-1,sim.simx_opmode_streaming)

while time.time()-startTime < 12:  
    returnCode5,position=sim.simxGetObjectPosition(clientID,iiwa7_handle_joint[5],-1,sim.simx_opmode_buffer)
    returnCode6,eulerAngles=sim.simxGetObjectOrientation(clientID,iiwa7_handle_joint[5],-1,sim.simx_opmode_buffer)
    if returnCode5==sim.simx_return_ok:
        if returnCode6==sim.simx_return_ok: 
            print ('from 5 to 6')
            print ('object position: ',position,'  object orientation: ',eulerAngles) 
    time.sleep(0.005)
    




