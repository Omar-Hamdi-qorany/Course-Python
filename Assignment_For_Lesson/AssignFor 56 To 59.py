#01
#قم بعمل Function تقوم بعمل عمليات حسابية بإسم calculate
#العمليات الحسابية هي الجمع والطرح والقسمة
#ال Function تقبل ثلاثة Parameters الرقم الأول والرقم الثاني ونوع العملية الحسابية وقم بتسميتهم كما تريد
#كل ما عليك هو تنفيذ العملية الحسابية بناء على المدخلات
#في حالة قام الشخص بكتابة نوع العملية الحسابية خطأ تظهر له رسالة أنه لا توجد هذه العملية
#العمليات الحسابية المتاحة هي add, subtract, multiply
#يمكن للشخص أن يكتب العملية الحسابية بحروف كبيرة أو صغيرة او Mix بدون مشكلة. مثلا add, ADD, aDd
#يمكن للشخص كتابة أول حرف فقط من العملية الحسابية فمثلا subtract يمكن أن يكتب S أو s
#إذا لم يكتب الشخص العملية الحسابية نهائيا قم بعمل العملية الإفتراضية وهي الجمع
def calculate(n1,n2,Type="Unknown"):
    if Type.strip().capitalize() == "Add" or  Type.strip().capitalize() =="A" or Type == "Unknown" :
        su_m = n1+n2
        print(f"n1+n2 = {su_m}")
    elif Type.strip().capitalize() == "Subtract" or  Type.strip().capitalize() =="S":
        sub = n1-n2
        print(f"n1-n2 = {sub}")
    elif Type.strip().capitalize() == "Multiply" or  Type.strip().capitalize() =="M":
        if n2 == 0:
            print("Can Not Dived Zero 0")
        else:
            multiply = n1/n2
            print(f"n1/n2 = {multiply}")
    else:
        print("This is operation not found")

calculate(10,20)#30
calculate(20,20,'a')#40
calculate(30,20,'AdD')#50
calculate(20,10,'s')#10
calculate(30,10,'suBTracT')#20
calculate(30,5,'m')#6
calculate(30,6,'mUltiplY')#5
calculate(10,10,'ff')#This is operation not found

#02
#قم بعمل Function تقوم بعمل عمليات حسابية بإسم addition
#ال Function تقبل عدد غير معلوم من ال Parameters
#كل ما عليك هو إيجاد حاصل جمع جميع الأرقام التي يتم تمريرها لل Function
#إذا كان الرقم 10 من ضمن الأرقام لا تقم بإضافته للعملية الحسابية
#إذا كان الرقم 5 من ضمن الأرقام قم بطرحه من باقي الأرقام بدلا من جمعه
def addition(*num):
    Sum = 0
    for n in num:
        if n == 10:
            continue
        elif n == 5:
            Sum -= n
        else:
            Sum += n
    #print(Sum)
    return Sum

print(addition(10,20,30,10,15))
print(addition(10,20,30,10,15,5,100))

#03
#قم بعمل Function تقوم بطباعة بيانات عن الشخص ومهاراته
#ال Function تقبل منك إسم الشخص وبعده عدد غير معلوم من المهارات
#كل ما عليك هو طباعة رسالة ترحيبية بالشخص ثم طباعة مهاراته تحت الإسم
#إذا لم يكن لديه مهارات يجب عليك إظهار رسالة تفيد أنه ليس لديه مهارات حتى الآن
def show_skills(name,*skills):
    if skills:
        print(f"Hello {name.strip().capitalize()} Your Skills Is")
        for skill in skills:
            print(f"- {skill}")
    else:
        print(f"Hello {name.strip().capitalize()} You Have No Skills To Show")

show_skills("   oMaR","HTML","CSS","JS","PHP")
show_skills("alI   ")

#04
#قم بعمل Function تقوم بطباعة رسالة ترحيب للشخص
#ال Function تطلب منك ثلاثة Parameters وهم إسم الشخص وسنه وبلده
#إذا لم يكتب الشخص أي بيانات تظهر رسالة إفتراضية
def say_hello(name = "Unknown", age = "Unknown" , country = "Unknown"):
    return(f"Hello {name} Your Age Is {age} And You Live In {country}")

print(say_hello("Osama" , 38 , "Egypt"))
print(say_hello())