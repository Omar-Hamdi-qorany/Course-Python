#قم بإنشاء Tuple مكونة من عنصر واحد وليكن إسمك بدون إستخدام الأقواس () 
#م قم بطباعة العنصر الوحيد في ال Tuple في السطر الأول
#وفي السطر الثاني قم بطباعة النوع لتتأكد ان النوع Tuple
name = "Omar",
print(name)
print(name[0])
print(type(name))


#02قم بإنشاء Tuple تحتوي على أسماء 3 من أصدقاءك وأول إسم يكون Osama
#إستخدم خبرتك وما تعلمته سابقا لتغيير أول إسم من Osama إلى Elzero
#قم بطباعة محتوى ال Tuple في السطر الأول
#قم بطباعة النوع للتأكد من أنه Tuple وليس نوع بيانات آخر
#في السطر الثالث قم بطباعة عدد العناصر داخل ال Tuple
friends = ("Osama", "Ahmed", "Sayed")
lis_friends = list(friends)
lis_friends[0] = "Elzero"
friends = tuple(lis_friends)
#or 
#friends = ("Elzero",) + friends[1:] هنا عملنا طابل جديد
# وحطينا بداله الطابل الجديد الي بحتوي علي عنصر واحد  مع اضافه الي الطابل القديم وحذف اول عنصر
print(friends)
print(type(friends))
print(len(friends))

#03 
#قم بإنشاء Tuple تحتوي على الأرقام من 1 إلى 3
#قم بإنشاء Tuple تحتوي على الحروف من A إلى C
#قم بعمل Concatenate لهم في Tuple جديدة وقم بطباعة محتواها في السطر الأول
#في السطر الثاني قم بحساب عدد العناصر الموجودة داخل ال Tuple الجديدة
nums = (1, 2, 3)
letters = ("A", "B", "C")
nums_and_letters_one = nums + letters
print(nums_and_letters_one)
print(f"{len(nums_and_letters_one)} Elements")

#04
#قم بإنشاء Tuple تحتوي على 4 عناصر بأي نوع بيانات تريده
#قم بعمل Destruct لل Tuple وقم بعمل Assign لأول قيمة للمتغير a وثاني قيمة للمتغير b ورابع قيمة للمتغير c
#قم بطباعة المتغير a, b, c كل واحد في سطر مختلف
#تأكد أنك قمت بعمل ال Destruct بسطر واحد فقط
my_tuple = (1, 2, 3, 4)
a,b,_,c = my_tuple
print(f"# {a}\n# {b}\n# {c}")