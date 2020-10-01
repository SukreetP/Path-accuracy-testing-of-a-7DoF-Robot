# -*- coding: utf-8 -*-
"""
Input:1. Each element(joint angle) is poped out from the List with configuration eg: [A1,A2,A3,A4,A5,A6,A7]
	2. Input configuration/list has to be already passed through IKT for singularity check
Output: Dictionary with pair of Configuration list and tag for test for positive, mid or negative range of joint limit eg :{A1_pos_test : [A1,A2,...A7]}
Test/Function: Particular joint angle say A1 is passed through test_A1_pos(), test_A2_mid and test_A3_neg. The joint angle if satisfies the test is used to create a list of configuartion eg. [A1,A2...A7] 

"""

import numpy as np
import math

def test_A1_pos(A1,A2=100.00,A3=30.00,A4=20.00,A5=0.00,A6=170.00,A7=100.00):
     l = [A1,A2,A3,A4,A5,A6,A7] 
    #  print(A1)
     ab = math.trunc(A1)
     d = {} #d  = dict()
     if ab in np.arange(169.00,172.00,0.001):                      
       d['A1_pos_test'] = l
      #  print(A1)
     return d
# print(test_A1_pos(169,0,0,0,0,0,0)) 
# print(test_A1_pos(float(169.08))) 

## Test Cases
print(test_A1_pos(169.3))
print(test_A1_pos(169.44))
print(test_A1_pos(169.49))
print(test_A1_pos(169.5))
print(test_A1_pos(169.69))
print(test_A1_pos(169.99))
print(test_A1_pos(170.0))
print(test_A1_pos(170.09))
print(test_A1_pos(170.2))
print(test_A1_pos(170.44))
print(test_A1_pos(170.5))
print(test_A1_pos(170.59))
print(test_A1_pos(170.69))
print(test_A1_pos(170.83))
print(test_A1_pos(170.87))
print(test_A1_pos(170.96))
print(test_A1_pos(170.99))


def test_A1_pos(A1,A2=100.00,A3=30.00,A4=20.00,A5=0.00,A6=170.00,A7=100.00):
     l = [A1,A2,A3,A4,A5,A6,A7] 
     # print(A1)
     ab = A1
     d = {}
     if ab in np.linspace(start=169.00,stop=171.00,num=1000, endpoint=False):                    
       d['A1_pos_test'] = l
      #  print(A1)
     return d

 
## Test Cases
print(test_A1_pos(169.3))
print(test_A1_pos(169.44))
print(test_A1_pos(169.49))
print(test_A1_pos(169.5))
print(test_A1_pos(169.69))
print(test_A1_pos(169.99))
print(test_A1_pos(170.0))
print(test_A1_pos(170.09))
print(test_A1_pos(170.2))
print(test_A1_pos(170.44))
print(test_A1_pos(170.5))
print(test_A1_pos(170.59))
print(test_A1_pos(170.69))
print(test_A1_pos(170.83))
print(test_A1_pos(170.87))
print(test_A1_pos(170.96))
print(test_A1_pos(170.99))


 
def test_A1_mid(A1,A2=100.00,A3=30.00,A4=20.00,A5=0.00,A6=170.00,A7=100.00):
     l = [A1,A2,A3,A4,A5,A6,A7] 
     # print(A1)
     ab = A1
     d = {} #d  = dict()
     if ab in np.linspace(start=0,stop=2.00,num=1000, endpoint=False):                    
       d['A1_pos_test'] = l
      #  print(A1)
     return d
# print(test_A1_pos(169,0,0,0,0,0,0)) 
# print(test_A1_pos(float(169.08))) 
 
## Test Cases
print(test_A1_mid(1.3))


def test_A1_neg(A1,A2=100.00,A3=30.00,A4=20.00,A5=0.00,A6=170.00,A7=100.00):
     l = [A1,A2,A3,A4,A5,A6,A7] 
     # print(A1)
     ab = A1
     d = {} #d  = dict()
     if ab in np.linspace(start=-170,stop=-169.00,num=1000, endpoint=False):                    
       d['A1_pos_test'] = l
      #  print(A1)
     return d
# print(test_A1_pos(169,0,0,0,0,0,0)) 
# print(test_A1_pos(float(169.08))) 
 
## Test Cases
print(test_A1_neg(-169))

 
def test_A1_pos(A1,A2=100.00,A3=30.00,A4=20.00,A5=0.00,A6=170.00,A7=100.00):
     l = [A1,A2,A3,A4,A5,A6,A7] 
    #  print(A1)
     ab = A1
     d = {}
     if ab in np.linspace(start=169.00,stop=171.00,num=1000, endpoint=False):                    
       d['A1_pos_test'] = l
      #  print(A1)
     return d

 
## Test Cases: test_A1_pos
print(test_A1_pos(169.3))
print(test_A1_pos(169.44))
print(test_A1_pos(169.49))
print(test_A1_pos(169.5))
print(test_A1_pos(169.69))
print(test_A1_pos(169.99))
print(test_A1_pos(170.0))
print(test_A1_pos(170.09))
print(test_A1_pos(170.2))
print(test_A1_pos(170.44))
print(test_A1_pos(170.5))
print(test_A1_pos(170.59))
print(test_A1_pos(170.69))
print(test_A1_pos(170.83))
print(test_A1_pos(170.87))
print(test_A1_pos(170.96))
print(test_A1_pos(170.99))


def test_A1_mid(A1,A2=100.00,A3=30.00,A4=20.00,A5=0.00,A6=170.00,A7=100.00):
     l = [A1,A2,A3,A4,A5,A6,A7] 
    #  print(A1)
     ab = A1
     d = {} 
     if ab in np.linspace(start=0,stop=2.00,num=1000, endpoint=False):                    
       d['A1_mid_test'] = l
      #  print(A1)
     return d
 
## Test Cases: test_A1_mid
print(test_A1_mid(1.3))

def test_A1_neg(A1,A2=100.00,A3=30.00,A4=20.00,A5=0.00,A6=170.00,A7=100.00):
     l = [A1,A2,A3,A4,A5,A6,A7] 
    #  print(A1)
     ab = A1
     d = {} 
     if ab in np.linspace(start=-170,stop=-169.00,num=1000, endpoint=False):                    
       d['A1_neg_test'] = l
      #  print(A1)
     return d

 
## Test Cases: test_A1_neg
print(test_A1_neg(-169.01))
print(test_A1_neg(-169.45))

def test_A2_pos(A1=100,A2=0,A3=30.00,A4=20.00,A5=0.00,A6=170.00,A7=100.00):
     l = [A1,A2,A3,A4,A5,A6,A7] 
    #  print(A2)
     ab = A2
     d = {}
     if ab in np.linspace(start=120.00,stop=121.00,num=1000, endpoint=False):                    
       d['A2_pos_test'] = l
      #  print(A2)
     return d

 
## Test Cases: test_A2_pos
print(test_A2_pos(A2=120.33))

def test_A2_mid(A1=100,A2=0,A3=30.00,A4=20.00,A5=0.00,A6=170.00,A7=100.00):
     l = [A1,A2,A3,A4,A5,A6,A7] 
    #  print(A2)
     ab = A2
     d = {} 
     if ab in np.linspace(start=0,stop=2.00,num=1000, endpoint=False):                    
       d['A2_mid_test'] = l
      #  print(A2)
     return d
 
## Test Cases: test_A2_mid
print(test_A2_mid(A2=1.3))

def test_A2_neg(A1=100,A2=0,A3=30.00,A4=20.00,A5=0.00,A6=170.00,A7=100.00):
     l = [A1,A2,A3,A4,A5,A6,A7] 
    #  print(A2)
     ab = A2
     d = {} 
     if ab in np.linspace(start=-120,stop=-119.00,num=1000, endpoint=False):                    
       d['A2_neg_test'] = l
      #  print(A2)
     return d

 
## Test Cases: test_A2_neg
print(test_A2_neg(A2=-119.01))


def test_A3_pos(A1=100,A2=100.00,A3=30.00,A4=20.00,A5=0.00,A6=170.00,A7=100.00):
     l = [A1,A2,A3,A4,A5,A6,A7] 
    #  print(A3)
     ab = A3
     d = {}
     if ab in np.linspace(start=169.00,stop=171.00,num=1000, endpoint=False):                    
       d['A3_pos_test'] = l
      #  print(A3)
     return d

 
## Test Cases: test_A3_pos
print(test_A3_pos(A3=169.3))


def test_A3_mid(A1=100,A2=100.00,A3=30.00,A4=20.00,A5=0.00,A6=170.00,A7=100.00):
     l = [A1,A2,A3,A4,A5,A6,A7] 
    #  print(A3)
     ab = A3
     d = {} 
     if ab in np.linspace(start=0,stop=2.00,num=1000, endpoint=False):                    
       d['A3_mid_test'] = l
      #  print(A3)
     return d
 
## Test Cases: test_A3_mid
print(test_A3_mid(A3=1.3))

def test_A3_neg(A1=100,A2=100.00,A3=30.00,A4=20.00,A5=0.00,A6=170.00,A7=100.00):
     l = [A1,A2,A3,A4,A5,A6,A7] 
    #  print(A3)
     ab = A3
     d = {} 
     if ab in np.linspace(start=-170,stop=-169.00,num=1000, endpoint=False):                    
       d['A3_neg_test'] = l
      #  print(A3)
     return d

 
## Test Cases: test_A3_neg
print(test_A3_neg(A3=-169.01))

def test_A4_pos(A1=100,A2=0,A3=30.00,A4=120.00,A5=0.00,A6=170.00,A7=100.00):
     l = [A1,A2,A3,A4,A5,A6,A7] 
    #  print(A4)
     ab = A4
     d = {}
     if ab in np.linspace(start=120.00,stop=121.00,num=1000, endpoint=False):                    
       d['A4_pos_test'] = l
      #  print(A4)
     return d

 
## Test Cases: test_A4_pos
print(test_A4_pos(A4=120.33))



def test_A4_mid(A1=100,A2=0,A3=30.00,A4=20.00,A5=0.00,A6=170.00,A7=100.00):
     l = [A1,A2,A3,A4,A5,A6,A7] 
    #  print(A4)
     ab = A4
     d = {} 
     if ab in np.linspace(start=0,stop=2.00,num=1000, endpoint=False):                    
       d['A4_mid_test'] = l
      #  print(A4)
     return d
 
## Test Cases: test_A4_mid
print(test_A4_mid(A4=1.3))

def test_A4_neg(A1=100,A2=0,A3=30.00,A4=20.00,A5=0.00,A6=170.00,A7=100.00):
     l = [A1,A2,A3,A4,A5,A6,A7] 
    #  print(A4)
     ab = A4
     d = {} 
     if ab in np.linspace(start=-120,stop=-119.00,num=1000, endpoint=False):                    
       d['A4_neg_test'] = l
      #  print(A4)
     return d

 
## Test Cases: test_A4_neg
print(test_A4_neg(A4=-119.01))

def test_A5_pos(A1=100,A2=100.00,A3=30.00,A4=20.00,A5=100.00,A6=170.00,A7=100.00):
     l = [A1,A2,A3,A4,A5,A6,A7] 
    #  print(A5)
     ab = A5
     d = {}
     if ab in np.linspace(start=169.00,stop=171.00,num=1000, endpoint=False):                    
       d['A5_pos_test'] = l
      #  print(A5)
     return d

 
## Test Cases: test_A5_pos
print(test_A5_pos(A5=169.3))


def test_A5_mid(A1=100,A2=100.00,A3=30.00,A4=20.00,A5=0.00,A6=170.00,A7=100.00):
     l = [A1,A2,A3,A4,A5,A6,A7] 
    #  print(A5)
     ab = A5
     d = {} 
     if ab in np.linspace(start=0,stop=2.00,num=1000, endpoint=False):                    
       d['A5_mid_test'] = l
      #  print(A5)
     return d
 
## Test Cases: test_A5_mid
print(test_A5_mid(A5=1.3))

def test_A5_neg(A1=100,A2=100.00,A3=30.00,A4=20.00,A5=0.00,A6=170.00,A7=100.00):
     l = [A1,A2,A3,A4,A5,A6,A7] 
    #  print(A5)
     ab = A5
     d = {} 
     if ab in np.linspace(start=-170,stop=-169.00,num=1000, endpoint=False):                    
       d['A5_neg_test'] = l
      #  print(A5)
     return d

 
## Test Cases: test_A5_neg
print(test_A5_neg(A5=-169.01))

def test_A6_pos(A1=100,A2=0,A3=30.00,A4=20.00,A5=0.00,A6=170.00,A7=100.00):
     l = [A1,A2,A3,A4,A5,A6,A7] 
    #  print(A6)
     ab = A6
     d = {}
     if ab in np.linspace(start=120.00,stop=121.00,num=1000, endpoint=False):                    
       d['A6_pos_test'] = l
      #  print(A6)
     return d

 
## Test Cases: test_A6_pos
print(test_A6_pos(A6=120.33))



def test_A6_mid(A1=100,A2=0,A3=30.00,A4=20.00,A5=0.00,A6=170.00,A7=100.00):
     l = [A1,A2,A3,A4,A5,A6,A7] 
    #  print(A6)
     ab = A6
     d = {} 
     if ab in np.linspace(start=0,stop=2.00,num=1000, endpoint=False):                    
       d['A6_mid_test'] = l
      #  print(A6)
     return d
 
## Test Cases: test_A2_mid
print(test_A6_mid(A6=1.3))

def test_A6_neg(A1=100,A2=0,A3=30.00,A4=20.00,A5=0.00,A6=170.00,A7=100.00):
     l = [A1,A2,A3,A4,A5,A6,A7] 
    #  print(A6)
     ab = A6
     d = {} 
     if ab in np.linspace(start=-120,stop=-119.00,num=1000, endpoint=False):                    
       d['A6_neg_test'] = l
      #  print(A6)
     return d

 
## Test Cases: test_A6_neg
print(test_A6_neg(A6=-119.01))

def test_A7_pos(A1=100,A2=100.00,A3=30.00,A4=20.00,A5=100.00,A6=170.00,A7=100.00):
     l = [A1,A2,A3,A4,A5,A6,A7] 
    #  print(A7)
     ab = A7
     d = {}
     if ab in np.linspace(start=174.00,stop=176.00,num=1000, endpoint=False):                    
       d['A7_pos_test'] = l
      #  print(A7)
     return d

 
## Test Cases: test_A7_pos
print(test_A7_pos(A7=174.3))


def test_A7_mid(A1=100,A2=100.00,A3=30.00,A4=20.00,A5=0.00,A6=170.00,A7=100.00):
     l = [A1,A2,A3,A4,A5,A6,A7] 
    #  print(A7)
     ab = A7
     d = {} 
     if ab in np.linspace(start=0,stop=2.00,num=1000, endpoint=False):                    
       d['A7_mid_test'] = l
      #  print(A7)
     return d
 
## Test Cases: test_A5_mid
print(test_A7_mid(A7=1.3))

def test_A7_neg(A1=100,A2=100.00,A3=30.00,A4=20.00,A5=0.00,A6=170.00,A7=100.00):
     l = [A1,A2,A3,A4,A5,A6,A7] 
    #  print(A7)
     ab = A7
     d = {} 
     if ab in np.linspace(start=-175,stop=-174.00,num=1000, endpoint=False):                    
       d['A7_neg_test'] = l
      #  print(A7)
     return d

 
## Test Cases: test_A7_neg
print(test_A7_neg(A7=-174.01))
