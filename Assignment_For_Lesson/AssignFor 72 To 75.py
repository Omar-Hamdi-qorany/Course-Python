#01
#قم بعمل Function بإسم remove_chars تزيل أول وآخر حرف من اي String
#قم بإستخدام ال map لتجعل هذه ال Function تمر على جميع عناصر ال List الموجودة في التكليف
#قم بعمل متغير بإسم cleaned_list وقم بتخزين نتيجة إستخدام ال map فيه
#قم بعمل Loop على المتغير cleaned_list لتطبع جميع الأسماء الموجودة في القائمة
#قم بإستخدام نفس المثال ولكن بإستخدام Lambda Function داخل ال Loop مباشرة

def remove_chars(name):
    if len(name) <= 2 :
        return ''
    else:
        return name[1:-1]
    
friends_map = ["AEmanS", "AAhmedS", "DSamehF", "LOsamaL"]
cleaned_list = map(remove_chars,friends_map)

for person in cleaned_list:
    print(person)

for n in map(lambda name :"" if len(name) <= 2  else name[1:-1], friends_map):
    print(n)

#02
#قم بعمل Function بإسم get_names تقوم بإرجاع الأسماء التي تنتهي بحرف ال m
#قم بإستخدام ال filter لتجعل هذه ال Function تمر على جميع عناصر ال List الموجودة في التكليف
#قم بعمل متغير بإسم names وقم بتخزين نتيجة إستخدام ال filter فيه
#قم بعمل Loop على المتغير names لتطبع جميع الأسماء الموجودة في القائمة
#قم بإستخدام نفس المثال ولكن بإستخدام Lambda Function داخل ال Loop مباشرة
def get_names(name):
    if name.endswith("m"):
        return name
    
friends_filter = ["Osama", "Wessam", "Amal", "Essam", "Gamal", "Othman"]

names = filter(get_names,friends_filter)

for Name in names:
    print(Name)

print("#"*30)
for Name in filter(lambda name : name.endswith("m"), friends_filter):
    print(Name)

#03
#قم بإستخدام ما تعلمته لتحسب حاصل ضرب جميع الأرقام الموجودة في القائمة nums
#يجب عليك أن تعرف ان القائمة يمكن أن تتغير عناصرها لذلك الحل لابد أن يعمل على اي قائمة
#قم بعمل نفس الحل بواسطة Lambda Function
from functools import reduce
nums = [2, 4, 6, 2]

def Multi_num(num1,num2):
    return num1*num2

result = reduce(Multi_num,nums)
print(result)
print("#"*30)
result2 = reduce(lambda num1,num2:num1*num2,nums)
print(result2)

#04
#قم بعمل Loop على ال Tuple التالية مع طباعة ال Index الخاص بكل عنصر
#يجب أن يبدأ ال Index من رقم 50
#إذا وجدت أرقام في ال Tuple قم بتجاهلها
#تأكد أن البيانات يتم طباعتها بطريقة معكوسة لكن ال Index بطريقة منظمة
#قم بعمل الحل بطريقتين مختلفتين

#The first way
skills = ("HTML", "CSS", 10, "PHP", "Python", 20, "JavaScript")
my_skils = enumerate(reversed(skills),50)
for index , skill in my_skils:
    if isinstance(skill,int):
        continue
    print(f"{index} - {skill}")

#The second way
filtered_skills = filter(lambda skill: not isinstance(skill, int), reversed(skills))

for index, skill in enumerate(filtered_skills, 50):
    print(f"{index} - {skill}")