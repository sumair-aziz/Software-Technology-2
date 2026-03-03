# -*- coding: utf-8 -*-
"""
Created on Mon Mar  2 15:53:56 2026

@author: EDGE
"""

class Vector:
    def __init__(self, data):
        if isinstance(data, int):
            self._coords = [0] * data
        else:
            self._coords = list(data)

    def __len__(self):
        return len(self._coords)

    def __str__(self):
        return "<" + ", ".join(str(x) for x in self._coords) + ">"
    
    def __getitem__(self, j):
        # return the jth coordinate of the vector.
        return self._coords[j]
    
    def __setitem__(self, j, val):
        #set the jth coordinate of vector to given value
        self._coords[j]=val
    
    def __add__(self, other):
        if isinstance(other, Vector):
            return Vector([a + b for a, b in zip(self._coords, other._coords)])
        else:
            return Vector([a + b for a, b in zip(self._coords, other)])

    def __radd__(self, other):
        return self.__add__(other)

    def __sub__(self, other):
        return Vector([a - b for a, b in zip(self._coords, other._coords)])

    def __neg__(self):
        return Vector([-a for a in self._coords])

    def __mul__(self, other):
        if isinstance(other, Vector):  # Dot product
            return sum(a * b for a, b in zip(self._coords, other._coords))
        else:  # Scalar multiplication
            return Vector([a * other for a in self._coords])

    def __rmul__(self, other):
        return self.__mul__(other)
    
    


# %% main

# Task 0: Test the Vector class with some sample data.
a=Vector(6)
print(a)

u = Vector([1, 2, 3])
print(u)

v = Vector([7, 8, 9])
print(v)

print(len(v))

# u [0] =1
# v [1] = 1
print ('u+v', u+v)

print('u-v', u-v)

print('v-u', v-u)

print ('-v', -v)





# %% 
# Task 1: Implement the  sub  method for the Vector class so that the expression 
# u-v returns a new vector instance representing the difference between two vectors.

u=Vector(3)
print ('u=', u)

v=Vector(3)
print ('v=', u)

u[0]=1
v[1]=1

print('u sub v=', u.__sub__(v))

print('using add (u-v):', u-v)



# %% Task 2: Testing the neg method fo the Vector class 

u = Vector(3)
print ('u=', u)
u[0]=1

#print('u neg=', u.__neg__())

print('u neg=', -u)


# %% Task 3: 
# The Vector class implementation provided in the question supports a 
# syntax such as v = u + [5, 3, 10, -2, 1], in which the sum of a vector 
# and list returns a new vector. However, the syntax v = [5, 3, 10, -2, 1] + u is illegal. 
# Explain how the Vector class definition can be revised so that this syntax generates a new vector.

u=Vector([4, 1, 1, 1])
# u[0]=1

# v=Vector(3)

print('u=',u)
print('v=',v)

k = u + [5, 3, 10, -2, 1]
print('using radd method:',k)

print('using add (u+v):', u+v)

# %% Task 4: Testing the revised rmul  method for the Vector class so that the expression 
# v * 3 returns a new vector with coordinates that are 3 times the respective coordinates of v.

v=Vector([1,2,3])
print('v=',v)

# u=Vector(3)
# print('u=')

# u[0]= 3
# v[1]=3
print('v=',v)
# print('u=', u)

print ('revised overloded rmul v=', v.__rmul__(10))
print('u=', u)



print ('revised overloded rmul v=', u.__rmul__(10))
print('u=', u)

print ('revised overloded rmul with v=', u.__rmul__(v[0]))


# %% Task 5: Implement the revised and overloaded mul  method, to provide additional 
# support for syntax 3 * v

 # see Scalar multiplication part in class __mul__
 
#  Testing 3 * v

v = Vector([1, 2, 3])
print('v =', v)

print('3 * v =', 3 * v)

print('v*2=', v * 2)


#%% Task 6:Enhance the  mul  method for the Vector class so that the expression u * v returns a 
# scalar that represents the dot product of the vectors

u = Vector([1, 2, 3])
v = Vector([4, 5, 6])

print("u * v =", u * v)

#%% task 7: 
# Modify the constructor so that if a single integer is sent, it produces a vector of that dimension with 
# all zeros (e.g., Vector(3) should produce <0,0,0> vector), but if a sequence of numbers is provided, 
# it produces a vector with coordinates based on that sequence (e.g.,Vector([1,2,3]) 
# should produce <1,2,3> vector).

print(Vector(3))
print(Vector([1, 2, 3]))

b=Vector(5)
print(b)









# print(u + v)
# print(u - v)
# print(-u)
# print(u * 3)
# print(3 * u)
# print(u * v)

