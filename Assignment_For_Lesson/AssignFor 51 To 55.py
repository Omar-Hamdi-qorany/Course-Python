#01
#لدينا قائمة List من الأرقام
#نريد عمل Loop عليهم لنستخرج الأرقام التي تقبل القسمة على رقم 5 ويرجع عدد صحيح
#نريد طباعة ترتيب الأرقام تلقائيا قبل كل رقم فيهم
#نريد طباعة الارقام من الأكبر للأصغر
#قم بطباعة رسالة تفيد إنتهاء ال Loop بنجاح
my_nums = [15, 81, 5, 17, 20, 21, 13]
my_nums.sort(reverse=True)
count = 0
print(my_nums)
for num in my_nums:
    if num%5 == 0:
        count+=1
        print(f"{count} => {num}")
    
print("All Numbers Printed")

#02
#قم بعمل Loop يطبع الأرقام من 1 إلى 20
#إذا كان الرقم أقل من 10 ضع قبله صفر
#قم بإستثناء الأرقام 6 و 8 و 12
#قم بطباعة رسالة تفيد إنتهاء ال Loop بنجاح
myRange = range(1,21)
for number in myRange:
    if number == 6 or number == 8 or number == 12:
        continue
    elif number < 10 :
            print(f"0{number}")
    else:
        print(number)
print("All Numbers Printed")

#03
#لديك قاموس يحتوي على المواد العلمية الخاصة بك وال Rank الذي حصلت عليه
#كل قيمة من القيم في ال Rank تساوي نقاط معينة
#ال A تساوي 100 وال B تساوي 80 وال C تساوي 40
#قم بإستخدام ما تعلمته سابقا لتخرج بالنتيجة التالية بدون التعديل على القاموس الأصلي
#قم بطباعة مجموع النقاط في النهاية بعد إنتهاء ال Loop
my_ranks = {'Math': 'A',"Science": 'B','Drawing': 'A','Sports': 'C'}
points = {"A": 100,"B": 80,"C": 40}
total = 0
for subject, rank in my_ranks.items():
    print(f"My Rank in {subject} Is {rank} And This Equal {points[rank]} Points")
    total += points[rank]
print(f"Total Points Is {total}")
#طريقه اخري بدون ال items()
# my_ranks = {'Math': 'A',"Science": 'B','Drawing': 'A','Sports': 'C'}
# A,B,C = 100 , 80, 40
# su_m = 0
# for rank in my_ranks:
#      if my_ranks[rank] == "A":
#           print(f"My Rank in {rank} Is {my_ranks[rank]} And This Equal {A} Points")
#           su_m += A
#      elif my_ranks[rank] == "B":
#           print(f"My Rank in {rank} Is {my_ranks[rank]} And This Equal {B} Points")
#           su_m += B
#      else:
#           print(f"My Rank in {rank} Is {my_ranks[rank]} And This Equal {C} Points")
#           su_m += C
# print(f"Total Points Is {su_m}")

#04
#لديك قاموس يحتوي على أسماء الطلبة وكل طالب لديه مجموعة من المواد العلمية ودرجاته فيها
#كل قيمة من القيم في ال Rank تساوي نقاط معينة
#ال A تساوي 100 وال B تساوي 80 وال C تساوي 40 وال D تساوي 20
#قم بإستخدام ما تعلمته سابقا لتخرج بالنتيجة التالية بدون التعديل على القاموس الأصلي
#يجب عليك طباعة المخرجات كما هي بالعلامات بكل شيء
#قم بعمل الحل مرة بطريقة عادية ومرة أخرى بإستخدام ال items()
students = {
  "Ahmed": {"Math": "A","Science": "D","Draw": "B","Sports": "C","Thinking": "A"},
  "Sayed": {"Math": "B","Science": "B","Draw": "B","Sports": "D","Thinking": "A"},
  "Mahmoud": {"Math": "D","Science": "A","Draw": "A","Sports": "B","Thinking": "B"}
}

# Without items()
students = {
  "Ahmed": {"Math": "A","Science": "D","Draw": "B","Sports": "C","Thinking": "A"},
  "Sayed": {"Math": "B","Science": "B","Draw": "B","Sports": "D","Thinking": "A"},
  "Mahmoud": {"Math": "D","Science": "A","Draw": "A","Sports": "B","Thinking": "B"}
}
points = {"A": 100,"B": 80,"C": 40,"D":20}
for student in students:
    total = 0  # إعادة تعيين النقاط لكل طالب
    print("-" * 30)
    print(f"-- Student Name => {student}")
    print("-" * 30)
    
    for subject in students[student]:
        score = points[students[student][subject]]
        print(f"- {subject} => {score} Points")
        #print(f"- {subject} => {points[students[student][subject]]} Points")
        total += score
        #total += points[students[student][subject]]
    print(f"Total Points For {student} Is {total}")


#With The items()
students = {
  "Ahmed": {"Math": "A","Science": "D","Draw": "B","Sports": "C","Thinking": "A"},
  "Sayed": {"Math": "B","Science": "B","Draw": "B","Sports": "D","Thinking": "A"},
  "Mahmoud": {"Math": "D","Science": "A","Draw": "A","Sports": "B","Thinking": "B"}
}
points = {"A": 100,"B": 80,"C": 40,"D":20}

for student , subjects in students.items():
    total = 0
    print("-" * 30)
    print(f"-- Student Name => {student}")
    print("-" * 30)
    for subject , Degree in subjects.items():
        score = points[Degree]
        print(f"- {subject} => {score} Points")
        total += score
    print(f"Total Points For {student} Is {total}")



