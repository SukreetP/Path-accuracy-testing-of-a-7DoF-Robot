
"""
Input_param: a1,a2...a7 are joint angles in degree
Output: True if value withing the range and False if value out of range	
Condition: For corresponding axis joint limit values are: [±170°,±120°,±170°,±120°,±170°,±120°,±175°]
"""
    

def check_joint_limit(a1,a2,a3,a4,a5,a6,a7):
	
    if a1 in range(-170,171) and a2 in range(-120,121) and a3 in range(-170,171) and a4 in range(-120,121) and a5 in range(-170,171) and a6 in range(-120,121) and a7 in range(-175,176):
        #print "feasible"
        return True
    else:
        #print "Not feasible"
        return False


#Test

#print(check_joint_limit(170,120,170,120,170,120,172))
#print(check_joint_limit(170,-121,170,120,170,120,172)) # a2 not feasible

#print(check_joint_limit(170,-121,170,120,170,120,176)) # a7 not feasible
