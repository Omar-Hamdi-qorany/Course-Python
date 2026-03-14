#01
#قم بعمل متغير بإسم name يحتوي على ال Input الخاص بإسم الشخص
#قم بالتأكد من أن أي مسافات قبل وبعد إسم الشخص سوف يتم إزالتها
#قم بالتأكد من أن إسم الشخص سوف يكون أول حرف Capital وجميع احروف الأخرى Small
#قم بطباعة الإسم مع رسالة ترحيبية
# Input
# "     osAmA   "
name = input("Please Write Your Name:")
print(f"Hello {name.strip().capitalize()}, Happy To See You Here")

# Needed Output
# "Hello Osama, Happy To See You Here."

#02
#قم بعمل متغير بإسم age يحتوي على ال Input الخاص بعمر الشخص
#قم بالتأكد من أن المدخل سوف يكون Integer وليس String
#إذا كان العمر أصغر من 16 قم بطباعة رسالة تعبر عن أن الموقع يحتوي على مقالات غير مناسبة لسن تحت ال 16
#إذا كان العمر 16 أو أكثر قم بطباعة رسالة ترحيبية تحتوي على العمر وأن الموقع مناسب للشخص

# Inputs

#16 # Input One
#24 # Input Two
age = int(input("Please Enter Your Age :").strip())
print(type(age))
messages = {
    0: f"Hello Your Age Is :{age}, Is Under 16, Some Articles Is Not Suitable For You.",
    1: f"Hello Your Age Is {age}, All Articles Is Suitable For You."
}
print(messages[min(age//16,1)])# min(age // 16, 1) هيرجع 0 لو العمر < 16، و1 لو >=16
# Needed Output
#"Hello Your Age Is Under 16, Some Articles Is Not Suitable For You" # If Age < 16
#"Hello Your Age Is {Age_Value_If_Larger_Than_16}, All Articles Is Suitable For You" # If Age Is 16+

#03
#قم بعمل متغيرين بإسم first_name و second_name يحتووا على Input فيه الإسم الأول والثاني للشخص
#قم بالتأكد من أن أي مسافات قبل وبعد الإسم الأول والثاني سوف يتم إزالتها
#قم بالتأكد من أن الإسم الأول والثاني أول حرف فيهم Capital والباقي Small
#قم بطباعة رسالة ترحيبية فيها الإسم الأول وأول حرف من الإسم الثاني فقط.

# Inputs
#"Osama" # First Name
#"Mohamed" # Second Name
first_Name = input("Please Write Your First Name: ").strip().capitalize()
second_Name = input("Please Write Your Second Name: ").strip().capitalize()
print(f"Hello {first_Name} {second_Name[0]}")

# Needed Output
# "Hello {First_Name} {First_Letter_From_Second_Name}." # Example "Osama M."

#04
#قم بعمل متغير باسم email يحتوي على ال Input الخاص بالبريد الإلكتروني للشخص
#قم بالتأكد من إزالة المسافات قبل وبعد البريد الإلكتروني
#قم بالتأكد من أن جميع الحروف سوف تكون صغيرة Lower Letters
#قم بطباعة رسالة في السطر الأول تحتوي على إسم الشخص فقط الموجود قبل علامة @ مع تحويل أول حرف لحرف كبير Capital
#قم بطباعة رسالة في السطر الثاني تحتوي على الموقع الموجود عليه البريد الإلكتروني فقط بدون ال Domain
#في السطر الثالث قم بطباعة ال Top Level Domain الموجود بعد ال "Dot"

# Inputs
#"Osama@Nn.Sa" # Email
theEmail = input('What\'s Your Email ?').strip().lower()
print(f"Your Name Is {theEmail[0:theEmail.index("@")].capitalize()}")
print(f"Email Service Provider Is {theEmail[theEmail.index("@")+1:theEmail.index(".")]}")
print(f"Top Level Domain Is {theEmail[theEmail.index(".")+1:]} ")

# Needed Output

#"Your Name Is Osama"
#"Email Service Provider Is nn"
#"Top Level Domain Is sa"