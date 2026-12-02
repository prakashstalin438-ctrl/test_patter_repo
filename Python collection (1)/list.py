                              ##########
#                              List 
                              ##########
   
    #> List is a collection which is ordered
    #> List is a collection which is changeable.
    #  List is a collection which Supports Duplicat elaments inside the list.
    #> List is a collection which is  Denoted by []
    #> List is Mutable.

#Code:
#    0  1     2    3     4      5       6       7   8    9   10  # Positive Index
a = [1,2.33,"hi",True,'alpha','beta','theta',33.44,666,100,12.33,1,2.33]
#                                                          -3  -2   -1      # access the negativ Index

#print(a,type(a))            # prints whole List#print(a[7])                        
#print(a[4])                 # access the negative Index
#print(a[0:13])              # start index : end before index;   
#print(a[-1])                # start index : end before index;   
#print(a[0:])                # start index : till end of List;       
#print(a[:5])               # from start of List: end before index
#print(a[:])                 # from start of List: till end of List
#print(a[::2])               # start index : end before index : jump
#print(a[::3])               # from start of List: till end of List: jump
#print()
#print(a[::-1])              # reversing a List using jump as -1


#                           List with Operator

#print([22,33,55,66] + [500,100,200])
#print([1,2,3,] * 5)

# Nested List

#     0               1                     2
#              0        1        2
#                             0 1 2 3

"""
a = ['hello',['green','blue',[1,2,3,4]],'apple']

print(a)
print(a[1])
print(a[0])
print(a[2])
print("-----------")
print(a[1][0])
print(a[1][1])
print(a[1][2])
print("-----------")
print(a[1][2][0])
print(a[1][2][1])
print(a[1][2][2])
print(a[1][2][3])
print(a[1][2][0:])
"""



# UnPack Lists

"""
mylist = ["apple", "banana", "orange"]
x, y, z = mylist
print(f"x = {x}")
print(f"y = {y}")
print(f"z = {z}")
"""
#    *If the values inside list is more than the variables it will not unpack*
"""
mylist = ["apple", "banana", "orange", "Mango"]
x, y, *z = mylist
print(f"x = {x}")
print(f"y = {y}")
print(f"z = {z}")
"""
# *you can use \*\<variable\> to unpack the remaining elements & Store it in a new List variable*

"""
mylist = ["apple", "banana", "orange", "Mango"]
x, *y, z = mylist
print(f"x = {x}")
print(f"y = {y}")
print(f"z = {z}")
"""

                                           #################
#                                           List Functions
                                           #################

#append()

# Adds an element at the end of the list
"""
a = [1,22,3.4,True,'hello',3.4]
a.append((200,500,600))
print(a)
"""

"""
a = [1,2,3,4,5]
a.append("Hello")
print(a)
"""
                              ###################
#                                    pop()
                              ################
# Removes the element at the end of the list
"""
a = [1,22,3.4,True,'hello',3.4]
a.pop()
print(a)
"""
"""
a = [1,22,3.4,True,'hello',3.4,200,500]
a.pop()
a.pop()
print(a)
"""
#Note: pop() is used twice, to it removes last two element from the list

                                     # pop(index)

#Removes the element at the specified index
"""
a = [1,22,3.4,True,'hello',3.4]
a.pop(1)
print(a)
"""

"""
a = [1,22,3.4,True,'hello',3.4]
a.pop(5)
print(a)
"""
#                                      insert()

# Adds an element at the specified position
"""
a = [1,22,3.4,True,'hello',3.4]
a.insert(4,100)                    #(position,value)
print(a)
"""
"""
a = [1,22,3.4,True,'hello',3.4]
a.insert(6,100.50)     #(position,value)
print(a)
"""
#                                   remove()

#Removes the item with the specified value
"""
a = [10,50,22,3.4,True,'hello',3.4,1,10,10]   # 1 = True , 0  = False
a.remove(3.4)    
print(a)
"""
#Note: In remove() it removes the value, In pop() it removes the value present at index.
# It only removes the 1st occurrence.
"""
a = [1,22,3.4,True,'hello',3.4]
a.remove(3.4)
a.remove(22)      
print(a)
"""
#clear()
#Removes all the elements from the list
"""
a = [1,22,3.4,True,'hello',3.4]
a.clear()   
print(a)
"""
#index()
#Returns the index of the first element occurrence with the specified value
"""
a = [1,50,22,3.4,True,'hello',3.4,False,1]
x = a.index(True) 
print(x)
"""
#  count()
#Returns the number of elements with the specified value

"""
a = [True,1,22,3.4,4,True,False,'hello',3.4,1,1,1,0,0,1,1,1,]
x = a.count(1)
print(x)
"""

# Note: In python True = 1, False = 0. So True is also included in counting
"""
a = [1,22,3.4,True,'hello',3.4,1,1,1,1,1,1,False]
x = a.count(False) 
print(x)
"""
# sort()

"""
a = [4,5,1,2,0,False,True]
a.sort() 
print(a)
"""
"""
a = ['a','d','n','h','z','c','e','g','g']
a.sort() 
print(a)
"""
# reverse()
#Reverses the order of the list
"""
a = [1,22,3.43,1,81,17,14,1,21]
a.reverse() 
print(a)
"""
"""
a = [1,22,3.43,1,81,17,14,1,21]
a.sort() 
a.reverse() 
print(a)
"""

# Note: To sort the list in descending order
# extend()
# Add the elements of a list/tuple to the end of the current list
"""
a = [1,22,3.43,1,81,17,14,1,21]
b = [111,222,333]
c = ["hai","hello",100]
b.extend(c)
a.extend(b)
print(c)
print(b) 
print(a)
"""
"""
a = [1,22,3.43,1,81,17,14,1,21]
b = (111,222,333)   # Its a tuple
print(b,type(b))
a.extend(b) 
print(a, type(a))
"""
"""
a = [1,22,3.43,1,81,17,14,1,21,"hai,100.50"]
b = (111,222,333,"hello",True)   # Its a tuple

print(f"a = {a}")
print(f"b = {b}")

print("\n After extending\n")

a.extend(b)
print(f"a = {a}")
"""



