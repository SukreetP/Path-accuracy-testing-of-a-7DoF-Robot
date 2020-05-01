
# Topic: 'Robotic path testing application'

A generated path needs to be executed by a robot (KUKA LBR iiwa7) and measured by an external sensor (OptiTrack V:120TRIO) for comparison. For this a robot application (using KUKA Sunrise.Workbench) that executes the path synchronously with the measurements of the sensor should be written and a rigid fixture for the tracking markers should be designed. To compare the data from the robot controller with the sensor it's output needs to be transformed into robot's base coordinate system (robot registration). The whole process should first be simulated in a Simulation environment CoppeliaSim (http://www.coppeliarobotics.com/). The Simulation environment can be also used to visualize the results of the comparison.


### robotic_path_testing_project
Creating an application for testing robotic paths for KUKA LBR iiwa7 - 12CP DE Project.

### For C++ 
Please load eigen libraries and use the below repo to check the working application
https://github.com/Cecilben/7_dof_iiwa

Soon we will be merged it with Robotic path testing application
