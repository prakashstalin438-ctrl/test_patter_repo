# Set  

"""
Set is a collection which is unordered  
Set is a collection which is unindexed 
Set is a collection which supports No duplicate  members  
Set is a collection which is Denoted by {}  
"""
# Set - Collection of Data Types


myset = {"a","a","a","b","b","b","c","c","c","c"}       # no duplicates, unordered, unindexed
#print(myset, type(myset))

#Create empty Set
a = set()
#print(a, type(a))

# Set Functions  
"""
 func name                | Description                                                      |
|--------------------------|------------------------------------------------------------------|
| union()                  | Return a set containing the union of sets                        |
| intersection()             Returns a set, that is the intersection of two or more sets      |
| difference()             | Returns a set containing the difference between two or more sets |
| symmetric_difference()   | Returns a set with the symmetric differences of two sets         |
| add()                    | Adds an element to the set                                       |
| pop()                    | Removes an element from the set                                  |
| remove()                 | Removes the specified element 
"""                                  
#union() - Return a set containing the union of sets
""" 
x = {"A","B","C",10,15}
y = {"A","C","E",10,70,100}

print(f"x = {x}")
print(f"y = {y}")

z = x.union(y)

print()
print(f"z = {z}")
""" 
# intersection() - Returns a set, that is the intersection of two or more sets
"""
x = {"A","B","C",10,15}
y = {"A","C","E",10,70,100}

print(f"x = {x}")
print(f"y = {y}")

z = x.intersection(y)

print()
print(f"z = {z}")
"""
# difference() - Returns a set containing the difference between two or more sets

"""
x = {"A","B","C",10,15}
y = {"A","C","E",10,70,100}

print(f"x = {x}")
print(f"y = {y}")

z = x.difference(y)

print()
print(f"z = {z}")
"""
#  symmetric_difference() - Returns a set with the symmetric differences of two sets         

"""
x = {"A","B","C",10,15}
y = {"A","C","E",10,70,100}

print(f"x = {x}")
print(f"y = {y}")

z = x.symmetric_difference(y)

print()
print(f"z = {z}")
"""
# add() - Adds an element to the set 
"""
x = {"A","B","C",10,15}
x.add(500)
print(x)
"""
# pop() - Removes random element from the set 
"""
x = {"A","B","C",10,15}
x.pop()
print(x)
"""

#remove() - Removes the specified element
"""
x = {"A","B","C",10,15}

x.remove("B")
x.remove("A")
x.pop()
print(x)
"""
