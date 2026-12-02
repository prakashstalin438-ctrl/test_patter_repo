#        0   1   2  3  4  5  6  7  8  9        Positive Index
#        H   E   L  L  O  W  O  R  L  D
#      -10  -9  -8 -7 -6 -5 -4- 3 -2 -1        Negative Index


#    0123456789# Positive Index
a = "helloworld"
#            -1    # Negative Index

# print(a)            # prints whole string
# print(a[9])         # access the positive Index
# print(a[-2])        # access the negative Index
# print(a[5:11])      # start index : end before index (1 to 8)
# print(a[0:-1])      # start index : end before index (3 to (-2))
# print(a[5:])        # start index : till end of string       
# print(a[:5])        # from start of string : end before index
# print(a[:])         # from start of string : till end of string
# print(a[0:10:5])    # start index : end before index : jump (0 to 9)
# print(a[::2])       # from start of string : till end of string : jump
# print(a[::-1])      # to reverse a string use jump as (-1)
  

#   String with Opertors

# print("hello" + "world")
# print()
# print("hello\n" * 10)

#                     String Functions

# isalpha()

"""
y = "Helloworld"
x = y.isalpha()
print(x)
"""
"""
y = "Helloworld"
print(y.isalpha())
"""
"""
print("helloworld".isalpha())
"""

# isdigit

"""
a = "1234"
x = a.isdigit()
print(x)
"""
"""
a = '1234hello'
x = a.isdigit()
print(x)
"""
"""
a = '1234'
x = a.isdigit()
print(x)
"""
#isalnum()
# Returns True if all characters in the string are alphabets and numeric
"""
a = '1234abc'
x = a.isalnum()
print(x)
"""
"""
a = 'abcd'
x = a.isalnum()
print(x)
"""
"""
a = 'abcd1234'
x = a.isalnum()
print(x)
"""
# islower()
"""
a = 'hello world123'
x = a.islower()
print(x)
"""
"""
a = 'HELLO WORLD13??/'
x = a.islower()
print(x)
"""
#Isupper()
"""
a = 'HELLO WORLD'
x = a.isupper()
print(x)
"""
"""
a = 'HELLO world'
x = a.isupper()
print(x)

"""
# upper()
#Converts the string into UPPER CASE
"""
a = 'Hello WorlD'
x = a.upper()
print(x)
"""
# Lower()
"""
a = 'HELLO WORLD'
x = a.lower()
print(x)
"""
# ends with()
"""
a = "ABCD Jeevan"
x = a.endswith("Jeevan")
print(x)
"""
#Startswith()
"""
a = "ABCD"
x = a.startswith("A")
print(x)
"""

#title()

#Converts The First Character Of Each Word To Uppercase
"""
a = '12345 hellO worLD'
x = a.title()
print(x)
"""
"""
a = 'HELLO WORLD Its a GreaT EaRTH'
x = a.title()
print(x)
"""
"""
a = "hello world"
x =a.title()
print(x)
"""
# Capitalize()
"""
a = "hellO WorlD"
x =a.capitalize()
print(x)
"""
"""
a = 'hELLO WORLD Its a GreaT EaRTH'
x = a.capitalize()
print(x)
"""
# swapcase()   
"""
a = "Hello sun Its a sunny day,"
x = a.swapcase()
print(x)
"""
#split() Splits the String at the Spectied Separator,and returns a list.
"""
a =  "Hello Its a sunny day"
x = a.split(" ")
print(x)
"""
"""
a =  "onomatopoeiao"
x = a.split("o")
print(x)
"""

#Join()
"""
a = ["Hello","world","I\'am","Moon"]
x = " ".join(a)
print(x)
"""
"""
print(" ".join(["hello","world","I\'am","earth"]))
"""
# interview question
"""
text = "This is a string"
words = text.split()
reversed_words = words[::-1]
result = " ".join(reversed_words)
print(result)
"""
# replace()
"""
a = "The quick brown fox jumps over the lazy dog idiom"
x = a.replace(" ","")
print(x)
"""
#Count()
"""
a = "The quick brown fox jumps over the lazy dog idiom"
x = a.count("T")
print(x)
"""

#find()
"""
a = "The quick queen"
x = a.find("z")
print(x)
"""
#index()
"""
a = "The quick queen"
x = a.index("z")
print(x)
"""

# String formatting

# format()-similar to fill in the blanks {} is used to act as Dash.
"""
price = 50
print("The price is ${} dollars".format(price))
"""
"""
Name = "Manjunathan"
City = "Chennai"
Country = "India"

print("Hello I\'am", Name,"I\'am from", City,",",Country,sep = " ")

"Hello Iam Manjunathan Iam from chennai, india" 
"""
"""
Quantity = 3
Item_No  = 500
Price = 50

myorder = "I want {0} pieces of item No {1} for ${2} dollars"

print(myorder.format(Quantity,Item_No,Price))
"""
"""
myorder = "I want {carename} it is a {model}"

print(myorder.format(carename = "ford", model = "mustang"))
"""
"""
text1 = "My name is {name},I am{age}".format(name = "Jone",age = 30)
text2 = "MY name is {},I am {}".format("Jone",30)
text3 = "MY age is {0},my name is {1}".format(30,"Jone")
print(text1)
print(text2)
print(text3)
"""
#% String format

#%d = integer
#%s = string
#%f = float with default,6 decimal places
#%.2f = float with two decimal places
#%.10f = float with ten decimal plases

"""
name = "John"
age = 23
hight = 160.15

print("%s is %d year old and hight is %.2f" %(name,age,hight))
"""
"""
lenth = 123.5050
wigth = 150.5000
hight = 7050.1500

print("lenth = %f,wigth = %.2f, hihgt = %.8f" %(lenth,wigth,hight))
"""
"""
quantity = 3
itamno   = 510
price    = 50

print(f"I want {quantity} pieces of item number {itamno} for $ {price} dollar.") 
"""
