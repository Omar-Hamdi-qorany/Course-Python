#021
# -----------------------------
# -- Lists --
# -----------
# [1] List Items Are Enclosed in Square Brackets
# [2] List Are Ordered, To Use Index To Access Item
# [3] List Are Mutable => Add, Delete, Edit
# [4] List Items Is Not Unique
# [5] List Can Have Different Data Types
# -----------------------------

myAwesomeList = ["One", "Two", "One", 1, 100.5, True]

print(myAwesomeList)  # Whole List
print(myAwesomeList[1])  # "Two"
print(myAwesomeList[-1])  # True
print(myAwesomeList[-3])  # 1

print(myAwesomeList[1:4])  # ['Two', 'One', 1]
print(myAwesomeList[:4])  # ['One', 'Two', 'One', 1]
print(myAwesomeList[1:])  # ['Two', 'One', 1, 100.5, True]

print(myAwesomeList[::1])  # ['One', 'Two', 'One', 1, 100.5, True]
print(myAwesomeList[::2])  # ['One', 'One', 100.5]

print(myAwesomeList)
# myAwesomeList[1] = 2
# myAwesomeList[-1] = False
# ['One', 2, One, 1, 100.5, False]
myAwesomeList[0:3] = ["A"] # ['A', 1, 100.5, True]
print(myAwesomeList)# ['A', 1, 100.5, True]

#022
# -------------------
# -- Lists Methods --
# -------------------

# append() هي بتضيف العنصر بعد اخر مكان انت ضايف فيه

myFriends = ["Osama", "Ahmed", "Sayed"]
myOldFriends = ["Haytham", "Samah", "Ali"]

myFriends.append("Alaa")
myFriends.append(100)
myFriends.append(150.200)
myFriends.append(True)
myFriends.append(myOldFriends)

print(myFriends)#["Osama","Ahmed","Sayed","Alaa","100","150.200","True",["Haytham","Samah","Ali"]]
print(myFriends[2])#'Sayed'
print(myFriends[6])#True
print(myFriends[7])#["Haytham", "Samah", "Ali"]
print(myFriends[7][2])#'Ali'

# extend() دي هنا بتضيف عناصر الليست وليست ل=الليست كعنصر في الليست الجديد

a = [1, 2, 3, 4]
b = ["A", "B", "C"]
c = ["One", "Two"]

a.extend(b)#[1,2,3,4,'A','B','C']
a.extend(c)#[1,2,3,4,'A','B','C','One','Two']

print(a)#[1,2,3,4,'A','B','C','One','Two']

# remove() بتحذف اول عنصر بس ومالها دعوة بالباقي 

x = [1, 2, 3, 4, 5, "Osama", True, "Osama", "Osama"]
x.remove("Osama")
print(x) #[1, 2, 3, 4, 5, True, "Osama", "Osama"]

# sort() هنا هي بتعمل انها ترتب القائمه ي ارقام بس يا حروف بس انما الاثنين مع بعض بتدي ايرور
#sort(reverse=False)by defualt
y = [1, 2, 100, 120, -10, 17, 29]
# y = ["A", "Z", "C"]
y.sort(reverse=True)
print(y)

# reverse() هنا بتعكس الليست فقط لاغير

z = [10, 1, 9, 80, 100, "Osama", 100]
z.reverse()
print(z)

#023
# -------------------
# -- Lists Methods --
# -------------------

# clear()

a = [1, 2, 3, 4]
a.clear()
print(a)#[]

# copy()

b = [1, 2, 3, 4]
c = b.copy()

print(b)  # Main List  [1, 2, 3, 4]
print(c)  # Copied List[1, 2, 3, 4]

b.append(5)

print(b)  # Main List  [1, 2, 3, 4,5]
print(c)  # Copied List[1, 2, 3, 4]

# count() بياخد مني رقم او حرف او كلمه ويقولي هي متكرره كام مرة

d = [1, 2, 3, 4, 3, 9, 10, 1, 2, 1]
print(d.count(1))

# index() بياخد حرف او كلمه او رقم ويقولي هي موقعها اي في الليست ولو مش موجودة بيدي ايرور

e = ["Osama", "Ahmed", "Sayed", "Ramy", "Ahmed", "Ramy"]
print(e.index("Ramy"))

# insert() هنا بتعمل نفس الي ال append بتعمله بس مع اضافه الموقع الي انا عايز اضيف فيه العنصر

f = [1, 2, 3, 4, 5, "A", "B"]
f.insert(0, "Test")
f.insert(-1, "Test")

print(f)#["Test",1, 2, 3, 4, 5, "A","Test" ,"B"]

# pop()هنا هي بتاخد رقم ال index الي انت عايز ترجعه

g = [1, 2, 3, 4, 5, "A", "B"]
print(g.pop(-3))#5

#024
# -----------------------------
# -- Tuple --
# -----------
# [1] Tuple Items Are Enclosed in Parentheses
# [2] You Can Remove The Parentheses If You Want
# [3] Tuple Are Ordered, To Use Index To Access Item
# [4] Tuple Are Immutable => You Cant Add or Delete
# [5] Tuple Items Is Not Unique
# [6] Tuple Can Have Different Data Types
# [7] Operators Used in Strings and Lists Available In Tuples
# -----------------------------

# Tuple Syntax & Type Test

myAwesomeTupleOne = ("Osama", "Ahmed")
myAwesomeTupleTwo = "Osama", "Ahmed"

print(myAwesomeTupleOne)
print(myAwesomeTupleTwo)

print(type(myAwesomeTupleOne))
print(type(myAwesomeTupleTwo))

# Tuple Indexing

myAwesomeTupleThree = (1, 2, 3, 4, 5)
print(myAwesomeTupleThree[0])#1
print(myAwesomeTupleThree[-1])#5
print(myAwesomeTupleThree[-3])#3

# Tuple Assign Values

myAwesomeTupleFour = (1, 2, 3, 4, 5)
# myAwesomeTupleFour[2] = "Three"
# print(myAwesomeTupleFour)  # 'tuple' object does not support item assignment

# Tuple Data

myAwesomeTupleFive = ("Osama", "Osama", 1, 2, 3, 100.5, True)
print(myAwesomeTupleFive[1])#Osama
print(myAwesomeTupleFive[-1])#True

#025
# -----------
# -- Tuple --
# -----------

# Tuple With One Element

myTuple1 = ("Osama",)
myTuple2 = "Osama",

print(myTuple1)
print(myTuple2)

print(type(myTuple1))
print(type(myTuple2))

print(len(myTuple1))
print(len(myTuple2))

# Tuple Concatenation

a = (1, 2, 3, 4)
b = (5, 6)

c = a + b
d = a + ("A", "B", True) + b

print(c)
print(d)

# Tuple, List, String Repeat (*)

myString = "Osama"
myList = [1, 2]
myTuple = ("A", "B")

print(myString * 6)
print(myList * 6)
print(myTuple * 6)

# Methods => count()

a = (1, 3, 7, 8, 2, 6, 5, 8)
print(a.count(8))

# Methods => index()

b = (1, 3, 7, 8, 2, 6, 5)
# print("The Position of Index Is: " + b.index(7))  # Error
print("The Position of Index Is: {:d}".format(b.index(7)))
print(f"The Position of Index Is: {b.index(7)}")

# Tuple Destruct هنا هو بيوزع التابل علي الفاريبول

a = ("A", "B", 4, "C")

x, y, _, z = a

print(x)
print(y)
print(z)

#026
# -----------------------------
# -- Set --
# ---------
# [1] Set Items Are Enclosed in Curly Braces
# [2] Set Items Are Not Ordered And Not Indexed
# [3] Set Indexing and Slicing Cant Be Done
# [4] Set Has Only Immutable Data Types (Numbers, Strings, Tuples) List and Dict Are Not
# [5] Set Items Is Unique
# -----------------------------

# Not Ordered And Not Indexed

mySetOne = {"Osama", "Ahmed", 100}
print(mySetOne)
# print(mySetOne[0])

# Slicing Cant Be Done

mySetTwo = {1, 2, 3, 4, 5, 6}
# print(mySetTwo[0:3])

# Has Only Immutable Data Types

# mySetThree = {"Osama", 100, 100.5, True, [1, 2, 3]} # unhashable type: 'list'
mySetThree = {"Osama", 100, 100.5, True, (1, 2, 3)}

print(mySetThree)

# Items Is Unique

mySetFour = {1, 2, "Osama", "One", "Osama", 1}
print(mySetFour)

#027
# -----------------
# -- Set Methods --
# -----------------

# clear()

a = {1, 2, 3}
a.clear()
print(a)

# union()

b = {"One", "Two", "Three"}
c = {"1", "2", "3"}
x = {"Zero", "Cool"}

print(b | c)
print(b.union(c, x))

# add()

d = {1, 2, 3, 4}
d.add(5)
d.add(6)
print(d)

# copy()

e = {1, 2, 3, 4}
f = e.copy()

print(e)
print(f)

e.add(6)

print(e)
print(f)

# remove()

g = {1, 2, 3, 4}
g.remove(1)
# g.remove(7) هي بتعمل ازاله لعنصر من السيت بس لو مش موجود بطلع ايرور
print(g)

# discard() هي هي نفس ال remove بس لو العنصر مش موجود مش بتطلع ايرور

h = {1, 2, 3, 4}
h.discard(1)
h.discard(7)
print(h)

# pop() بيرجع قيمه عشوائيه من السيت

i = {"A", True, 1, 2, 3, 4, 5}
print(i.pop())

# update()

j = {1, 2, 3}
k = {1, "A", "B", 2}
j.update(['Html', "Css"])
j.update(k)

print(j)

#028
# -----------------
# -- Set Methods --
# -----------------

# difference()

a = {1, 2, 3, 4}
b = {1, 2, 3, "Osama", "Ahmed"}
print(a)#{1, 2, 3, 4}
print(a.difference(b))  # a - b{4}
print(a)#{1, 2, 3, 4}

print("=" * 40)  # Separator

# difference_update()

c = {1, 2, 3, 4}
d = {1, 2, "Osama", "Ahmed"}
print(c)#{1, 2, 3, 4}
c.difference_update(d)  # c - d
print(c)#{3,4}

print("=" * 40)  # Separator

# intersection()

e = {1, 2, 3, 4, "X", "Osama"}
f = {"Osama", "X", 2}
print(e)#{1, 2, 3, 4, "X", "Osama"}
print(e.intersection(f))  # e & f {2, "X", "Osama"}
print(e)#{1, 2, 3, 4, "X", "Osama"}

print("=" * 40)  # Separator

# intersection_update()

g = {1, 2, 3, 4, "X", "Osama"}
h = {"Osama", "X", 2}
print(g)#{1, 2, 3, 4, "X", "Osama"}
g.intersection_update(h)  # g & h
print(g)#{2, "X", "Osama"}

print("=" * 40)  # Separator

# symmetric_difference()بتجيب الي مش موجود في الاثنين

i = {1, 2, 3, 4, 5, "X"}
j = {"Osama", "Zero", 1, 2, 4, "X"}
print(i) #{1, 2, 3, 4, 5, "X"}
print(i.symmetric_difference(j))  # i ^ j{3, "Zero", 5, "Osama"}
print(i) #{1, 2, 3, 4, 5, "X"}

print("=" * 40)  # Separator

# symmetric_difference_update() بتجيب الي مش موجود في الاثنين مع تحديث السيت

k = {1, 2, 3, 4, 5, "X"}
l = {"Osama", "Zero", 1, 2, 4, "X"}
print(k)#{1, 2, 3, 4, 5, "X"}
k.symmetric_difference_update(l)  # k ^ l
print(k) #{3, "Zero", 5, "Osama"}

#029
# -----------------
# -- Set Methods --
# -----------------

# issuperset() بتأكد هل السيت دي العناصر الي فيه كلها من السيت الاصليه

a = {1, 2, 3, 4}
b = {1, 2, 3}
c = {1, 2, 3, 4, 5}

print(a.issuperset(b))  # True
print(a.issuperset(c))  # False

print("=" * 50)

# issubset() هنا يعتبر عكس الي فوق بتأكد السيت الاصليه جزء من السيت الي ببعتها

d = {1, 2, 3, 4}
e = {1, 2, 3}
f = {1, 2, 3, 4, 5}

print(d.issubset(e))  # False
print(d.issubset(f))  # True

print("=" * 50)

# isdisjoint() هنا بنتاكد ان ال2 سيت مختلفين تماما عن بعض

g = {1, 2, 3, 4}
h = {1, 2, 3}
i = {10, 11, 12}

print(g.isdisjoint(h))  # False
print(g.isdisjoint(i))  # True