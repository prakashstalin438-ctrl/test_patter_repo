                            #########
#                             Tuple
                            #########
#Tuple is a collection which is Ordered  
#Tuple is a collection which is UnChangeable  
#Tuple is a collection which Supports Duplicate elements inside the List 
#Tuple is a collection which is denoted by ()  
#Tuple is Immutable
                   ####################################
#                    tuple - Collection of Data Types
                   ####################################

#          0  1      2    3    4      5 - indexes
mytuple = (1,2.55,"Hello",4,"World",False,7,8.99,9,10,1,1,1,1,1,1,1) # Duplicates allowed
#print(mytuple, type(mytuple))

#print(mytuple[4])       # ordered

#mytuple[0] = 100        # unchangable, throws error

# Tuple Index - Every Element in a Tuple has indexes  
"""
| 0   | 1    | 2    | 3    | 4       | 5      | 6       | 7     | 8   | 9   | 10    |
|-----|------|------|------|---------|--------|---------|-------|-----|-----|-------|
| 1   | 2.33 | "Hi" | True | "Alpha" | "Beta" | "Theta" | 33.55 | 666 | 100 | 12.33 |
| -11 | -10  | -9   | -8   | -7      | -6     | -5      | -4    | -3  | -2  | -1    |
"""
#    0  1     2    3     4      5       6       7   8    9   10  # Positive Index
a = (1,2.33,"hi",True,"alpha","beta","theta",33.55,666,100,12.33)
#                                                   -3  -2   -1  
#print(a,type(a))            # prints whole List
#print(a[6])         # access the positive Index
#print(a[-1])        # access the negative Index
#print(a[1:9])       # start index : end before index;   
#print(a[3:-1])      # start index : end before index;   
#print(a[4:])        # start index : till end of List;       
#print(a[:-1])        # from start of List: end before index
#print(a[:])         # from start of List: till end of List
#print(a[0:-1:2])    # start index : end before index : jump
#print(a[::5])       # from start of List: till end of List: jump
#print(a[::-1])      # reversing a List using jump as -1
                                    ###############
#                                     Nested Tuple
                                    ###############
# Nested Tuple

#       0                1                 2
#                0       1       2
#                             0 1 2 3
a = ('hello',('green','blue',(1,2,3,4)),'apple')

#print(a)
#print("\n----------------------\n")
#print(a[0])
#print(a[1])
#print(a[2])
#print("\n----------------------\n")
#print(a[1][0])
#print(a[1][1])
#print(a[1][2])
#print("\n----------------------\n")
#print(a[1][2][0])
#print(a[1][2][1])
#print(a[1][2][2])
#print(a[1][2][3])
#print("\n----------------------\n")
#print(a[1][2][0:])

  #                         Create Empty Tuple
"""
a = ()
print(a, type(a))

b = list()
c = set()
print(b, type(b))
print(c,type(c))
"""
#                          Tuple with Operator
"""
print((1,2,3) + (33,44,55,66))
print((1,2,3) * 5)
"""
# UnPack Tuple
"""
mytuple = ("apple", "banana", "orange")
x, y, z = mytuple
print(f"x = {x}")
print(f"y = {y}")
print(f"z = {z}")
"""
# If the values inside tuple is more than the variables it will not unpack
"""
mytuple = ("apple", "banana", "orange", "Mango")
x, *y, z = mytuple
print(f"x = {x}")
print(f"y = {y}")
print(f"z = {z}")
"""
# you can use *<variable> to unpack the remaining elements & Store it in a new **List** variable
"""
mytuple = ("apple", "banana", "orange", "Mango","greps")
x, y, *z = mytuple
print(f"x = {x}")
print(f"y = {y}")
print(f"z = {z}")
"""
# Tuple Functions  
"""
| func name | Description                                                                     |
|-----------|---------------------------------------------------------------------------------|
| count()   | Returns the number of times a specified value occurs in a tuple               |
| index()   | Searches the tuple for a specified value and returns the position of where it was found |
"""

# index()
"""
a = (0,2,1,1,1,1,2,2,3,3,True,"hello")
x = a.index("hello")
print(x)        
"""
# count()
"""
a = (2,1,1,1,1,2,2,3,3,True,"hello")
x = a.count(True)
print(x)
"""
