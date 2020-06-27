import math
import matplotlib.pyplot as plt
import numpy as np
import PyKDL
from scipy.spatial.transform import Rotation as SciRot
from scipy.spatial.transform import Slerp
from AxisTrajectoryGenerator import AxisTrajectoryGenerator
from CartesianTrajectoryGenerator import CartesianTrajectoryGenerator
from KdlHelpers import *

def ptp(self, dest_frame, speed=1.0):
    if speed > 1:
        speed = 1.0

    target_joint_poses = PyKDL.JntArray(self.chain.getNrOfJoints())
    start_config = list_to_jntArray(self.current_joint_poses)
    ret = self.IKSolver.CartToJnt(start_config, dest_frame, target_joint_poses)
    if ret != 0:
        print("Warning no IK solution found")
        exit(-1)

    start_pose = np.array(self.current_joint_poses)
    goal_pose = np.asarray(jntArray_to_list(target_joint_poses))
    time_array, poses = self.ptp_traj_gen.genSyncMove(start_pose, goal_pose, self.copeliaSimConnector.get_dt(),
                                                      speed)

    msg_list = []

    for i in xrange(time_array.shape[0]):
        msg = JointState()
        for joint in poses:
            msg.position.append(joint[i])
        msg_list.append(msg)

    for msg in msg_list:
        self._publish_joint_pose(msg)


def lin(self, dest_frame, speed=1.0):
    if speed > 1:
        speed = 1.0

    def simple_ptp(dest_frame):
        target_joint_poses = PyKDL.JntArray(self.chain.getNrOfJoints())
        start_config = list_to_jntArray(self.current_joint_poses)
        ret = self.IKSolver.CartToJnt(start_config, dest_frame, target_joint_poses)
        if ret != 0:
            print("Warning no IK solution found")
            exit(-1)

        msg = JointState()
        msg.position = jntArray_to_list(target_joint_poses)
        self._publish_joint_pose(msg)

    current_pose = self.get_current_cartesian_tcp_pose()
    current_quat = current_pose.M.GetQuaternion()
    goal_quat = dest_frame.M.GetQuaternion()
    quat = SciRot.from_quat(quat=[current_quat, goal_quat], normalized=True)

    dt = self.copeliaSimConnector.sim_time_step
    start_pose3 = np.array([current_pose.p[0], current_pose.p[1], current_pose.p[2]])
    end_pose3 = np.array([dest_frame.p[0], dest_frame.p[1], dest_frame.p[2]])
    time, poses3 = self.lin_traj_gen.genMove(start_pose3, end_pose3, dt, speed)

    key_times = [0, time[-1]]
    slerp = Slerp(key_times, quat)

    interp_rots = slerp(time)

    frames = []
    for i in range(len(poses3)):
        rot_matrix = interp_rots.as_euler('zyx')[i]
        rot = PyKDL.Rotation.EulerZYX(rot_matrix[0], rot_matrix[1], rot_matrix[2])
        frame = PyKDL.Frame(rot, PyKDL.Vector(poses3[i][0], poses3[i][1], poses3[i][2]))
        frames.append(frame)

    for frame in frames:
        simple_ptp(frame)
