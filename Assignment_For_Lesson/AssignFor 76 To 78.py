#01
#قم بإستدعاء أي Module يقوم بإنشاء أرقام عشوائية
#قم بتوليد رقم عشوائي ما بين 10 و 50 واطبع الرسالة مثل المثال
#في السطر الثاني قم بتوليد رقم عشوائي زوجي فقط ما بين 2 و 10 شاهد المثال لترى الرسالة
#في السطر الثالث قم بتوليد رقم عشوائي فردي فقط ما بين 1 و 9 شاهد المثال لترى الرسالة
#قم بطباعة جميع ال Methods الموجودة في ال Module الذي إستخدمته

from random import *
print(random())
print(f"Random Number Between 10 And 50 => {randrange(10,50)}")
print(f"Random Even Number Between 2 And 10 => {randrange(2,10,2)}")
print(f"Random Odd Number Between 3 And 9 => {randrange(3,9,2)}")
print(dir(random))

#02
#قم بإنشاء Folder بإسم Python في أي مكان تريده
#قم بإنشاء ملف بإسم main.py
#قم بإنشاء ملف آخر بإسم my_mod.py
#داخل ملف my_mod.py قم بإنشاء Two Functions
#ال Functions تكون أسمائها كالتالي say_hello و say_welcome
#say_hello تقوم بإرجاع إسمك وقبله كلمة Hello و say_welcome تقوم بإرجاع إسمك وقبله كلمة Welcome
#في ملف main.py قم بإستدعاء ال my_mod.py
#في ملف main.py قم بإستخدام جميع ال Functions الموجودة في ملف my_mod.py

# تم عمل المطلوب في مجلد ال Python 

#03
#قم بالتكملة على ما سبق
# قم بإستدعاء ال say_welcome فقط من ملف my_mod.py في الملف الأصلي main.py
#قم بمناداة ال say_welcome في الملف الأصلي main.py

#تم عمل المطلوب 

#04
#قم بالتكملة على ما سبق
#قم بإستدعاء ال say_welcome فقط من ملف my_mod.py في الملف الأصلي main.py مع تسميتها بإسم new_welcome
#قم بمناداة ال new_welcome في الملف الأصلي main.py


