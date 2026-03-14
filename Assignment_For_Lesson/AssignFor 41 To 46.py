#01
#قم بعمل متغيرين بإسم num1, num2 ويكونوا Input يحتوي على الرقم الأول والثاني
#قم بعمل متغير ثالث بإسم operation يكون عبارة عن Input يحتوي على نوع العملية الحسابية
#قم بالتأكد من أن متغيرات الأرقام عبارة عن Integer ولا يوجد مسافات قبلهم ولا بعدهم
#قم بالتأكد أن المتغير الخاص بالعملية الحسابية لا توجد مسافات قبله ولا بعده
#قم بجلب الرقم الأول والثاني والعملية الحسابية من المدخلات ثم قم بالعملية بناء على الأرقام والعملية الحسابية سواء كانت + – * / %
num1 = int(input("please enter first number=>").strip())
num2 = int(input("please enter second number=>").strip())
operation = input("Please enter type operation '-' or '+' or '*' or '/' or '%'").strip()
print(f"{type(num1)} \n{type(num2)}")
if operation == '-':    
    result = num1 - num2
    print(f"num1 - num2 = {result}")
    
elif operation == '+':
    result = num1 + num2
    print(f"num1 + num2 = {result}")

elif operation == '*':
    result = num1 * num2
    print(f"num1 * num2 = {result}")

elif operation == '/':
    if num2 == 0:
        print("Cannot divide by zero")
    
    else:
        result = num1 / num2
        print(f"num1 / num2 = {result}")

elif operation == '%':
    result = num1 % num2
    print(f"num1 % num2 = {result}")

else:
    print("Invalid Operation")

#02
#قم بعمل متغير فيه سن الشخص والقيمة الخاصة به 17
#قم بعمل دالة شرطية مختصرة If Condition في سطر واحد فقط بإستخدام Ternary Conditional Operator
#في حالة كان العمر أكبر من 16 تظهر رسالة أن التطبيق مناسب لك وغير ذلك التطبيق غير مناسب لك

#تحسين من عندي ممكن نخلي ال age for input
#age = int(input("please enter your age => "))

age = 17
print("App Is Suitable For You" if age>16 else "App Is Not Suitable For You")

#03
#قم بعمل Input يقبل منك العمر الخاص بالشخص
#تأكد أن المدخل عبارة عن Integer
#المطلوب طباعة عمرك بالشهور والأسابيع والأيام والساعات والدقائق والثواني
#المطلوب طباعة كل وحدة من وحدات الوقت في سطر منفصل
#يجب التأكد من أن العمر أكبر من 10 وأقل من 100 وفي حالة غير ذلك إطبع رسالة تفيد أن العمر خارج النطاق.
my_Age = int(input("please enter your age => "))

if my_Age>10 and my_Age<100:
    months = my_Age * 12
    weeks  = months * 4
    days   = my_Age * 365
    hours  = days * 24
    minutes= hours * 60
    seconds= minutes * 60
    print(f"Your Age In Months Is {months} Months")
    print(f"Your Age In Weeks Is {weeks} Weeks")
    print(f"Your Age In Days Is {days} Days")
    print(f"Your Age In Hours Is {hours} Hours")
    print(f"Your Age In Minutes Is {months} Minutes")
    print(f"Your Age In Seconds Is {seconds} Seconds")
else:
    print("Your Age Is Outside Range")

#04
#لديك قائمة فيها أسماء بلاد عربية وأخرى غير عربية
#لديك قيمة خصومات مخزنة في متغير باسم discount
#قم بعمل Input يحتوي على إسم البلد الخاصة بالشخص وقم بتخزينه في متغير بإسم country
# قم بالتأكد من أن إسم البلد أول حرف فيه Capital ولا توجد مسافات قبله ولا بعده
#قم بفحص إذا كانت البلد موجودة في قائمة البلاد
#في حالة كانت موجودة قم بطباعة رسالة تفيد أنه لديك خصم معين ثم قم بحساب الخصم
#في حالة كانت غير موجودة في البلاد قم بطباعة رسالة تفيد أنه لا توجد خصومات وقم بطباعة المبلغ كما هو
#قم بتجربة إدخال بلد موجودة مرة وبلد غير موجودة مرة لتتأكد من الحل

countries = ["Egypt", "Palestine", "Syria", "Yemen", "KSA", "USA", "Bahrain", "England"]
country = input("Input Your Country").strip().capitalize()
price = 100
discount = 30
if country in countries:
    print(f"Your Country Eligible For Discount And The Price After Discount Is ${price-discount}")
else:
    print(f"Your Country Not Eligible For Discount And The Price Is ${price}")