#01
friends = ["Osama", "Ahmed", "Sayed", "Ali", "Mahmoud"]
print(friends[0])#Osama
print(friends.__getitem__(0))#Osama
print(friends[:1][0])#Osama

print(friends[-1])#Mahmoud
print(friends.__getitem__(-1))#Mahmoud
print(friends[-1:][0])#Mahmoud

print(friends)#['Osama', 'Ahmed', 'Sayed', 'Ali', 'Mahmoud']

#print(friends.pop())#Mahmoud#ملاحظه هنا الpop بتحذف العنصر القائمه 
#print(friends.pop(0))#Osama
#print(friends)#['Ahmed', 'Sayed', 'Ali']

#02  من القائمة السابقة قم بطباعة الأسماء الفردية في السطر الأول وفي السطر الثاني قم بطباعة الأسماء الزوجية
print("#"*20)
print(friends[0::2])#['Osama', 'Sayed', 'Mahmoud']
print(friends[1::2])#['Ahmed', 'Ali']

print("#"*20)
#03
# Needed Output
# "Ahmed", "Sayed", "Ali",
# "Ali", "Mahmoud"

print(friends[1:4])
#or print([friends[1], friends[2], friends[3]])

print(friends[-2:])
#or print([friends[len(friends)-2], friends[len(friends)-1]])

print("#"*20)
#04 قم بتحديث آخر أسمين في القائمة لإسم “Elzero”
friends[-2:] = ["Elzero","Elzero"]
print(friends)

print("#"*20)
#05قم بإضافة إسم من أصدقائك للقائمة في أول القائمة أولا ثم قم بإضافة إسم آخر في نهاية القائمة

friendss = ["Osama", "Ahmed", "Sayed"]

friendss.insert(0,"Nasser")
#or friendss.insert(len(friendss), "Salem")
friendss.append("Salem")
print(friendss)

print("#"*20)
#06قم بحذف أول إسمين من القائمة ثم بعدها في سطر آخر قم بإزالة آخر إسم من القائمة
del friendss[0:2] #orfriendss.pop(0) #orfriendss.pop(0)
print(friendss)
#orfriendss.pop()
del friendss[-1]
print(friendss)

print("#"*20)
#07قم بإنشاء قائمتين آخريين فيهم المزيد من الأصدقاء ثم قم بضمهم على أول قائمة لتخرج بالقائمة النهائية فيها جميع الأصدقاء
friend_s = ["Ahmed", "Sayed"]
employees = ["Samah", "Eman"]
school = ["Ramy", "Shady"]
friend_s.extend(employees + school)
# friends.extend(employees)
# friends.extend(school)
print(friend_s)

print("#"*20)
#08قم بترتيب الأسماء في القائمة في السطر الأول من A إلى Z وفي السطر الثاني من Z إلى A
fri_ends = ["Ahmed", "Sayed", "Samah", "Eman", "Ramy", "Shady"]
fri_ends.sort()
print(fri_ends)
fri_ends.sort(reverse=True)
print(fri_ends)
#نسخة مختصرة جدًا للطباعة مباشرة من A→Z وZ→A بدون تعديل القائمة الأصلية:
print(sorted(fri_ends))
# ترتيب من Z → A
print(sorted(fri_ends, reverse=True))

#09قم بحساب عدد الأصدقاء داخل القائمة
friend_s = ["Ahmed", "Sayed", "Samah", "Eman", "Ramy", "Shady"]
print(len(friend_s))


#10  قم بعمل قائمة فيها لغات البرمجة المشهورة وداخلها قائمة فرعية
#  فيها أسماء أطر عمل مشهورة ثم في
#  السطر الأول قم بطباعة إسم اول اطار عمل في القائمة الفرعية
#  وفي السطر الثاني إسم آخر إطار عمل في القائمة الفرعية
#  مع مراعاة أن القائمة الفرعية يمكن أن تزيد ولكنها دائما
#  آخر عنصر في القائمة الرئيسية
print("#"*20)

technologies = ["Html", "CSS", "JS", "Python", ["Django", "Flask", "Web"]]
print(technologies[-1][0])
print(technologies[-1][-1])
#or
# print(technologies[-1][0], technologies[-1][-1], sep="\n")
