#01
#قم بعمل متغير بإسم num عبارة عن Input يقبل من الشخص رقم معين
#تأكد أن الرقم نوعه Int وأنه أكبر من 0 وإذا لم يكن أكبر من 0 قم بطباعة رسالة تفيد ذلك
#بعد إدخال الرقم قم بطباعة الرقم الأصغر منه مباشرة فالأصغر فالأصغر حتى تصل لرقم 1
#يجب عدم طباعة الرقم نفسه وعدم طباعة رقم 0
#إذا كانت الأرقام تحتوي على رقم 6 لا تطبعه من ضمن الأرقام
#بعد الإنتهاء من طباعة الأرقام قم بطباعة رسالة تفيد أن طباعة جميع الأرقام تمت بنجاح مع كتابة كم عدد الأرقام التي تم طباعتها
num = int(input("please enter any number =>").strip())
count = 0
if num>0 :
    current = num-1
    while current > 0:
        if current != 6:
            print(current)
            count +=1
        current -=1
    print(f"{count} Numbers Printed Successfully.")
else:
    print("Number 0 Is Not Larger Than 0")

#02
#قم بإنشاء قائمة فيها خمس من أصدقائك ثم تأكد أن فيهم إسمين على الأقل مكتوبين بحروف صغيرة والباقي أول حرف من الإسم Capital
#قم بإستخدام While Loop لطباعة الأسماء كلها مع تجاهل الأسماء التي تبدأ بحروف صغيرة
#قم بطباعة عدد الأسماء التي تم تجاهلها ويجب أن تكون بطريقة برمجية وليست يدوية
friends = ["Mohamed", "Shady", "ahmed", "eman", "Sherif"]
coun_t = 0
i = 0
while i<len(friends):
    if friends[i].istitle():
        print(friends[i])
        coun_t += 1
    i+=1
print(f"Friends Printed And Ignored Names Count Is {len(friends)-coun_t}")

#03
#قم بكتابة سطر واحد فقط لطباعة محتوى ال List كاملة
#لا تقم بتعديل أي شيء في ال Code
skills = ["HTML", "CSS", "JavaScript", "PHP", "Python"]
while skills:
    print(skills.pop(0))

#04
# قم بإنشاء List فارغة سوف تحتوي لاحقا على أسماء أصدقائك وضعها في متغير بإسم my_friends
#قم بتحديد أقصى عدد للأصدقاء لإضافتهم في القائمة هو 4
#قم بعمل Input يطلب منك إسم الشخص الذي تريد إضافته للقائمة
#إذا كان إسم الشخص كاملا عبارة عن حروف كبيرة Uppercase قم برفض الشخص وإظهار رسالة تفيد أن الإسم غير صالح
#إذا كان الإسم كله حروف صغيرة قم بتحويل أول حرف فقط لحرف كبير ثم قم بإضافته للقائمة
#بعد إضافة الإسم تطبع معه رسالة تفيد أنك قمت بتحويل أول حرف لحرف كبير
#يجب طباعة إسم الشخص مع الرسالة الخاصة بالإضافة
#في حالة قام الشخص بكتابة إسم وأول حرف فيه كبير قم بإضافته مباشرة وإطبع رسالة تفيد الإضافة
#في حالة تم إضافة الإسم ومازال هناك مكان آخر في القائمة قم بإظهار ال Input ليقوم بإضافة إسم آخر حتى تمتليء القائمة
#مع كل إضافة قم بكتابة رسالة تفيد كم عدد الأسماء المتبقية في القائمة قبل أن تمتليء
#كل إسم يتم إضافته يجب أن يتم إزالة المسافات من قبله وبعده إن وجدت
my_friends=[]
max_friends = 4
while len(my_friends)<max_friends:
    name =  input("Please Write Best Friends ").strip()
    if name.isupper():
        print("The name is invalid")
    elif name.islower():
        my_friends.append(name.capitalize())
        print(f"Friend {name.capitalize()} Added => 1st Letter Become Capital")
    elif name.istitle():
        my_friends.append(name)
        print(f"The Name '{name}' has been added to the list.")
    else:
        print("The name is invalid Please Write The Name Title or Lower ")
    print(f"Number of names remaining on the list {max_friends-len(my_friends)}")

print(len(my_friends))
print(my_friends)
    
