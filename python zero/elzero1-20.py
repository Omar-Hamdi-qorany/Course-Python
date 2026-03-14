#004
# -------------------------------
# Informations About File
# License
# Who Created The File
# When The File Created
# Why The File Created
# Write Beside The Programming Line
# Write Before The Programming Line
# Prevent Code From Run
# -------------------------------
# This is Comment
print("I Love Python")  # This is Inline Comment
print("Programming")  # I Used This Method Because of Bla Bla Bla
print("Programming")  # If You Used Test Method Will Through Error

"""
This is
Not
Multiple
Line
Comments
"""
#006
# ----------------------------
# type()
# All Data in Python is Object
# ----------------------------
print(type(10))  # int => Integer
print(type(100))  # int => Integer
print(type(-50))  # int => Integer

print(type(100.9))  # float => Floating Point Number
print(type(1.950950))  # float => Floating Point Number
print(type(-100.9595))  # float => Floating Point Number

print(type("Hello Python"))  # str => String

print(type([1, 2, 3, 4, 5]))  # list => List

print(type((1, 2, 3, 4, 5)))  # tuple => Tuple

print(type({"One": 1, "Two": 2, "Three": 3}))  # dict => Dictionary

print(type(2 == 2))  # bool => Boolean  

#007
# --------------------------------------
# -- Variables --
# ---------------
# Syntax => [Variable Name] [Assignment Operator] [Value]
#
# Name Convention and Rules
# [1] Can Start With (a-z A-Z) Or Underscore
# [2] You Cannot With Num Or Special Characters
# [3] Can Include (0-9) Or Underscore
# [4] Cannot Include Special Characters
# [5] Name is Not Like name [ Case Sensitive ]
# --------------------------------------
name = "Osama Elzero"  # Single Word => Normal
myName = "Osama Elzero"  # Two Words => camelCase
my_name = "Osama Elzero"  # Two Words => snake_case

print(name)
print(myName)
print(my_name)

#008
# ---------------
# -- Variables --
# ---------------
# Source Code : Original Code You Write it in Computer
# Translation : Converting Source Code Into Machine Language
# Compilation : Translate Code Before Run Time
# Run-Time : Period App Take To Executing Commands
# Interpreted : Code Translated On The Fly During Execution
# --------------------------------------------------------
# Reserved Words
help("keywords")
a, b, c = 1, 2, 3

print(a)
print(b)
print(c)

#009
# ----------------------------
# Escape Sequences Characters
# \b => Back Space
# \newline => Escape New Line + \
# \\ => Escape Back Slash
# \' => Escape Single Quotes
# \" => Escape Double Quotes
# \n => Line Feed
# \r => Carriage Return
# \t => Horizontal Tab
# \xhh => Character Hex Value
# ----------------------------
# Back Space
print("Hello\bWorld")  # Will Remove o

# Escape New Line + Back Slash
print("Hello \
I Love \
Python")

# Escape Back Slash
print("I Love Back Slash \\")

# Escape Single Quote
print('I Love Single Quote \'Test\' or "Test" ')

# Escape Double Quotes
print("I Love Double Quotes \"Test\"  or 'Tes'")

# Line Feed
print("Hello World\nSecond Line")

# Carriage Return
print("123456\rAbcde")

# Horizontal Tab
print("Hello\tPython")

# Character Hex Value
print("\x4F\x73")

#010
# -------------------
# -- Concatenation --
# -------------------

msg = "I Love"
lang = "Python"
print(msg + " " + lang)

full = msg + " " + lang
print(full)

a = "First \
Second \
Third"

b = "A \
B \
C"

print(a + "\n" + b)

####print("Hello " + 1)  # Error

#011

# -------------
# -- Strings --
# -------------
myStringOne = 'This is Single Quote'
myStringTwo = "This is Double Quotes"

print(myStringOne)
print(myStringTwo)

myStringThree = 'This is Single Quote "Test"'
myStringFour = "This is Double Quotes 'Test'"

print(myStringThree)
print(myStringFour)

myStringFive = '''First
Second 'Test' "Test"
Third'''

myStringSix = """First
Second "Test" \\\ 'Test'
Third"""

print(myStringFive)
print(myStringSix)

#012
# ---------------------------------
# Strings Indexing & Slicing
# [1] All Data in Python is Object
# [2] Object Contain Elements
# [3] Every Element Has Its Own Index
# [4] Python Use Zero Based Indexing ( Index Start From Zero )
# [5] Use Square Brackets To Access Element
# [6] Enable Accessing Parts Of Strings, Tuples or Lists
# ---------------------------------

# Indexing ( Access Single Item )

myString = "I Love Python"

print(myString[0])  # Index 0 => I
print(myString[9])  # Index 9 => t

print(myString[-1])  # Index -1 => First Character From End
print(myString[-6])  # Index -6 => 6th Character From End

# Slicing ( Access Multiple Sequence Items )
# [Start:End] End Not Included
# [Start:End:Steps]

print(myString[8:11])  # yth
print(myString[3:5])  # ov

print(myString[:10])  # If Start Is Not Here Will Start From 0 (I Love Pyt)
print(myString[5:])  # If End Is Not Here Will Go To The End (e Python)
print(myString[:])  # Full Data

print(myString[0::1])  # Full Data
print(myString[::1])  # Full Data

print(myString[::2])
print(myString[::3])

#013

# ---------------------
# -- Strings Methods --
# ---------------------

# strip() rstrip() lstrip()

a = "    I Love Python    "
print(a.strip())
print(a.rstrip())
print(a.lstrip())

a = "#####I Love Python####"
print(a.strip("#"))  # I Love Python
print(a.rstrip("#")) # #####I Love Python
print(a.lstrip("#")) # I Love Python####

a = "@#@#@#I Love Python@#@#@#"
print(a.strip("@#"))  # I Love Python
print(a.rstrip("@#")) # @#@#@#I Love Python
print(a.lstrip("@#")) # I Love Python@#@#@#

# title()

b = "I Love 2d Graphics and 3g Technology and python"
print(b.title()) # I Love 2D Graphics And 3G Technology And Python

# capitalize() هنا بتخلي الحروف الي بعد الارقام small زي ماهي

b = "I Love 2d Graphics and 3g Technology and python"
print(b.capitalize()) 

# zfill بيعمل باترن للارقام وبينظمها وبياخد ال width بيكون عبارة عن عدد الارقام الي انا عايزها

c, d, e, f = "1", "11", "111", "1111"

print(c)
print(d)
print(e)
print(f)

print(c.zfill(4))
print(d.zfill(4))
print(e.zfill(4))
print(f.zfill(4))

# upper()

g = "osama"

print(g.upper()) # OSAMA

# lower()

h = "OSama" 

print(h.lower()) # osama

#014
# ---------------------
# -- Strings Methods --
# ---------------------

# split() rsplit() هي بتقوم بتحويل البيانات الي list by defualt space

a = "I Love Python and PHP and MySQL"
print(a.split()) # ['I' ,'Love' ,'Python' ,'and' ,'PHP' ,'and' ,'MySQL']

b = "I-Love-Python-and-PHP-and-MySQL"
print(b.split("-")) # ['I' ,'Love' ,'Python' ,'and' ,'PHP' ,'and' ,'MySQL']

c = "I-Love-Python-and-PHP-and-MySQL"
print(c.split("-", 3)) # ['I' ,'Love' ,'Python' ,['and-PHP-and-MySQL']]

d = "I-Love-Python-and-PHP-and-MySQL"
print(d.rsplit("-", 3)) # ['I-Love-Python-and' ] 'PHP','and' ,'MySQL']

# center(عدد , special character) الديفلت Spaces

e = "Osama"
print(e.center(9))  # Spaces   Osama  
print(e.center(9, "#"))  # Hashes ##Osama##
print(e.center(15, "@"))  # @ @@@@@Osama@@@@@

# count() بياخد مني الحرف او الكلمه الي عايز اعرف هي موجوده كام مره و ممكن احدد يبدأ من اندكس كام الي كام 

f = "I Love Python and PHP Because PHP is Easy"
print(f.count("PHP"))  # 2 PHP Words
print(f.count("PHP", 0, 25))  # Only One PHP Word

# swapcase() بيحول الحروف من الجمله الي عندي من upper for lower او العكس 

g = "I Love Python"
h = "i lOVE pYTHON"

print(g.swapcase()) # i lOVE pYTHON
print(h.swapcase()) # I Love Python

# startswith() 
# هنا بيرجع صح او خطأ بسأله هو الجمله بتبدأ
#  بحرف كذا لو محددتش من اندكس كام الي كام هو بيحسب من اول الجمله

i = "I Love Python"
print(i.startswith("I")) # True
print(i.startswith("S")) # False
print(i.startswith("P", 7, 12)) #True

# endswith() هنا عكس الي قبلها بنسأل هي بتنتهي بإيه ملحوظه عند تحديد الاندكس النهايه مش include

j = "I Love Python"
print(j.endswith("n")) # True
print(j.endswith("S")) # False
print(j.endswith("e", 2, 6)) # True

#015
# ---------------------
# -- Strings Methods --
# ---------------------

# index(SubString, Start, End) هنا ببحث عن موقع حرف

a = "I Love Python"
print(a.index("P"))  # Index Number 7
print(a.index("P", 0, 10))  # Index Number 7
# print(a.index("P", 0, 5))  # Through Error بيجيب ايرور لان الايليمنت مش موجود في الميثود الي بعدها بيرجع -1

# find(SubString, Start, End) هي هي الي فوق بس الفرق ان الحرف الي ببحث عنه لو مش موجود بيرجع -1

b = "I Love Python"
print(b.find("P"))  # Index Number 7
print(b.find("P", 0, 10))  # Index Number 7
print(b.find("P", 0, 5))  # -1

# rjust(Width, Fill Char) ljust(Width, Fill Char) يعتبر نفس ال center 

c = "Osama"
print(c.rjust(10))      #      Osama
print(c.rjust(10, "#")) # #####Osama

d = "Osama"
print(d.ljust(10))      # Osama     
print(d.ljust(10, "#")) # Osama#####

# splitlines() بترجع كل السطور في ليست 

e = """First Line
Second Line
Third Line"""

print(e.splitlines()) # ['First Line' ,'Second Line' ,'Third Line']

f = "First Line\nSecond Line\nThird Line"

print(f.splitlines()) # ['First Line' ,'Second Line' ,'Third Line']

# expandtabs() بستخدمها لزياده وتقليل عدد المساحه في التاب 

g = "Hello\tWorld\tI\tLove\tPython"
print(g.expandtabs(2)) # Hello  World  I  Love  Python

one = "I Love Python And 3G"
two = "I Love Python And 3g"
print(one.istitle()) # True 
print(two.istitle()) # False

three = " "
four = ""
print(three.isspace()) # True
print(four.isspace())  # False

five = 'i love python'
six = 'I Love Python'
print(five.islower()) # True
print(six.islower())  # False

seven = "osama_elzero"
eight = "OsamaElzero100"
nine = "Osama--Elzero100"
#هنا بستخدم لتأكد انه ينفع اسم فاريبول
print(seven.isidentifier()) # True
print(eight.isidentifier()) # True
print(nine.isidentifier())  # False

x = "AaaaaBbbbbb"
y = "AaaaaBbbbbb111"
print(x.isalpha()) # True
print(y.isalpha()) # False [alpha هي عباره عن الحروف من a-z or A-Z]

u = "AaaaaBbbbbb"
z = "AaaaaBbbbbb111"
print(u.isalnum()) # True [alpha هي عباره عن الحروف من a-z or A-Z and 0-9]
print(z.isalnum()) # True

#016
# ---------------------
# -- Strings Methods --
# ---------------------
# replace(Old Value, New Value, Count)
a = "Hello One Two Three One One"
print(a.replace("One", "1"))    # Hello 1 Two Three 1 1
print(a.replace("One", "1", 1)) # Hello 1 Two Three One One
print(a.replace("One", "1", 2)) # Hello 1 Two Three 1 One

# join(Iterable) هنا لازم العنصر يكون Iterable يعني ينفع الوب عليه وهي شغلها انها ترجع الكلام الي str

myList = ["Osama", "Mohamed", "Elsayed"]
print("-".join(myList))        # Osama-Mohamed-Elsayed
print(" ".join(myList))        # Osama Mohamed Elsayed
print(", ".join(myList))       # Osama, Mohamed, Elsayed
print(type(", ".join(myList))) # str

#017
# ------------------------
# -- Strings Formatting --
# ------------------------

name = "Osama"
age = 36
rank = 10

print("My Name is: " + name)
# print("My Name is: " + name + " and My Age is: " + age)  # Type Error

print("My Name is: %s" % "Osama")
print("My Name is: %s" % name)
print("My Name is: %s and My Age is: %d" % (name, age))
print("My Name is: %s and My Age is: %d and My Rank is: %f" % (name, age, rank))

# %s => String
# %d => Number
# %f => Float

n = "Osama"
l = "Python"
y = 10

print("My Name is %s Iam %s Developer With %d Years Exp" % (n, l, y))

# Control Floating Point Number

myNumber = 10
print("My Number is: %d" % myNumber)   # 10
print("My Number is: %f" % myNumber)   # 10.000000
print("My Number is: %.2f" % myNumber) # 10.00

# Truncate String

myLongString = "Hello Peoples of Elzero Web School I Love You All"
print("Message is %s" % myLongString)
print("Message is %.5s" % myLongString) # Hello

#018
# ---------------------------------
# -- Strings Formatting New Ways --
# ---------------------------------

name = "Osama"
age = 36
rank = 10

print("My Name is: " + name)
# print("My Name is: " + name + " and My Age is: " + age)  # Type Error

print("My Name is: {}".format("Osama"))
print("My Name is: {}".format(name))
print("My Name is: {} My Age: {}".format(name, age))
print("My Name is: {:s} Age: {:d} & Rank is: {:f}".format(name, age, rank))

# {:s} => String
# {:d} => Number
# {:f} => Float

n = "Osama"
l = "Python"
y = 10

print("My Name is {} Iam {} Developer With {:d} Years Exp".format(n, l, y))

# Control Floating Point Number

myNumber = 10
print("My Number is: {:d}".format(myNumber))
print("My Number is: {:f}".format(myNumber))
print("My Number is: {:.2f}".format(myNumber))

# Truncate String

myLongString = "Hello Peoples of Elzero Web School I Love You All"
print("Message is {}".format(myLongString))
print("Message is {:.5s}".format(myLongString))
print("Message is {:.13s}".format(myLongString))

# Format Money

myMoney = 500162350198

print("My Money in Bank Is: {:d}".format(myMoney))
print("My Money in Bank Is: {:_d}".format(myMoney))
print("My Money in Bank Is: {:,d}".format(myMoney))

# ReArrange Items

a, b, c = "One", "Two", "Three"
print("Hello {} {} {}".format(a, b, c))  # Hello One Two Three
print("Hello {1} {2} {0}".format(a, b, c))  # Hello Two Three One
print("Hello {2} {0} {1}".format(a, b, c))  # Hello Three One Two

x, y, z = 10, 20, 30
print("Hello {} {} {}".format(x, y, z))
print("Hello {1:d} {2:d} {0:d}".format(x, y, z))
print("Hello {2:f} {0:f} {1:f}".format(x, y, z))
print("Hello {2:.2f} {0:.4f} {1:.5f}".format(x, y, z))

# Format in Version 3.6+

myName = "Osama"
myAge = 36

print("My Name is : {myName} and My Age is : {myAge}")
print(f"My Name is : {myName} and My Age is : {myAge}")

#019
# -------------
# -- Numbers --
# -------------

# Integer

print(type(1))
print(type(100))
print(type(10))
print(type(-10))
print(type(-110))

# Float

print(type(1.500))
print(type(100.99))
print(type(-10.99))
print(type(0.99))
print(type(-0.99))

# Complex

myComplexNumber = 5+6j

print(type(myComplexNumber))

print("Real Part Is: {}".format(myComplexNumber.real))

print("Imaginary Part Is: {}".format(myComplexNumber.imag))

# [1] You Can Convert From Int To Float or Complex
# [2] You Can Convert From Float To Int or Complex
# [3] You Cannot Convert Complex To Any Type

print(100)
print(float(100))
print(complex(100))

print(10.50)
print(int(10.50))
print(complex(10.50))

print(10+9j)
print(int(10+9j)) #error becusae can not convert for complex to integer

#020
# --------------------------
# -- Arithmetic Operators --
# --------------------------
# [+] Addition
# [-] Subtraction
# [*] Multiplication
# [/] Division
# [%] Modulus
# [**] Exponent
# [//] Floor Division
# --------------------------

# Addition

print(10 + 30)  # 40
print(-10 + 20)  # 10
print(1 + 2.66)  # 3.66
print(1.2 + 1.2)  # 2.4

# Subtraction

print(60 - 30)  # 30
print(-30 - 20)  # -50
print(-30 - -20)  # -10
print(5.66 - 3.44)  # 2.22

# Multiplication

print(10 * 3)  # 30
print(5 + 10 * 100)  # 1005
print((5 + 10) * 100)  # 1500

# Division

print(100 / 20)  # 5.0
print(int(100 / 20))  # 5

# Modulus

print(8 % 2)  # 0
print(9 % 2)  # 1
print(20 % 5)  # 0
print(22 % 5)  # 2

# Exponent

print(2 ** 5)  # 32
print(2 * 2 * 2 * 2 * 2)  # 32
print(5 ** 4)  # 625
print(5 * 5 * 5 * 5)  # 625

# Floor Division

print(100 // 20)  # 5
print(119 // 20)  # 5
print(120 // 20)  # 6
print(140 // 20)  # 7
print(142 // 20)  # 7