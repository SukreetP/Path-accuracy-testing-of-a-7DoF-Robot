import pytest
import numpy
import math,cmath
from src import transformations as transform
from src.inverse_kinematics import InverseKinematics


cfg_test = [30,-45,60,75,-20,95,-80]
cfg_to_radians_test = transform.convert_degree_to_radians(cfg_test)


def test_inverse_kinematics_psi_90():
    # TEST 1:
    # Given:
    gc = [-1, 1, 1]
    x = InverseKinematics(-299.08957306, -542.70041488, 678.83033423, 0.02228755, -0.32473277, 0.09474228, gc, cfg_to_radians_test, 90)
    trajectory_test = [103.4592, -74.0793, -102.6432, 75, 83.2529, 56.2043, -21.7825]
    # When:
    trajectory_received = x.inverseKinematics()
    # Then:
    assert trajectory_test == trajectory_received

    #TEST 2:
    # Given:
    gc = [1, 1, 1]
    x = InverseKinematics(-299.08957306, -542.70041488, 678.83033423, 0.02228755, -0.32473277, 0.09474228,gc,cfg_to_radians_test,90)
    # When:
    trajectory_received = x.inverseKinematics()
    trajectory_test = [-76.5408,   74.0793,   77.3568,   75,   83.2529,   56.2043,  -21.7825]
    # Then:
    assert trajectory_test == trajectory_received


def test_inverse_kinematics_psi_0():

    # TEST 3:
    # Given:
    gc = [-1, 1, 1]
    x = InverseKinematics(-299.08957306, -542.70041488, 678.83033423, 0.02228755, -0.32473277, 0.09474228, gc,cfg_to_radians_test, 0)
    # When:
    trajectory_received = x.inverseKinematics()
    trajectory_test = "No solution exists within the limits"
    # Then:
    assert trajectory_test == trajectory_received

    #TEST 4:
    # Given:
    gc = [1, 1, 1]
    x = InverseKinematics(-299.08957306, -542.70041488, 678.83033423, 0.02228755, -0.32473277, 0.09474228,gc,cfg_to_radians_test,0)
    # When:
    trajectory_received = x.inverseKinematics()
    trajectory_test = [-115.8158,  107.2721, 0, 75, -143.2641,   25.8884,  -90.9575]
    # Then:
    assert trajectory_test == trajectory_received


def test_inverse_kinematics_psi_minus90():

    #TEST 5:
    # Given:
    gc = [-1, 1, 1]
    x = InverseKinematics(-299.08957306, -542.70041488, 678.83033423, 0.02228755, -0.32473277, 0.09474228,gc,cfg_to_radians_test,-90)
    # When:
    trajectory_received = x.inverseKinematics()
    trajectory_test = [24.9092,  -74.0793,  102.6432,   75,  -58.1839,   76.2154, -102.7805]
    # Then:
    assert trajectory_test == trajectory_received

    #TEST 6:
    # Given:
    gc = [1, 1, 1]
    x = InverseKinematics(-299.08957306, -542.70041488, 678.83033423, 0.02228755, -0.32473277, 0.09474228,gc,cfg_to_radians_test,-90)
    # When:
    trajectory_received = x.inverseKinematics()
    trajectory_test = [-155.0908,   74.0793,  -77.3568,   75,  -58.1839,   76.2154, -102.7805]
    # Then:
    assert trajectory_test == trajectory_received

