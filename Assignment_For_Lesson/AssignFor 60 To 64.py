#01
#قم بعمل ال Function المناسبة التي تخرج جميع المخرجات الموجودة في الأمثلة التالية
#البيانات يمكن أن تزيد أو تنقص
def get_score(**student_grade):
    for subject,grade in student_grade.items():
        print(f"{subject} => {grade}")
    
get_score(Math=90, Science=80, Language=70)
get_score(Logic=70, Problems=60)

#02
#قم بعمل ال Function المناسبة التي تخرج جميع المخرجات الموجودة في الأمثلة التالية
#لدينا بيانات جديدة وهي إسم الشخص
#البيانات يمكن أن تزيد أو تنقص
#إذا لم يتم كتابة الإسم لا تظهر السطر الترحيبي الأول
#إذا لم يكن لديه مهارات قم بإظهار رسالة تفيد أنه لا يوجد لديه Score كما في المثال
# Hello Osama This Is Your Score Table:
def get_people_scores(student_name="Unknown", **student_Grade):
    
    name = student_name.strip().capitalize()

    if student_name != "Unknown":
        print(f"Hello {name}", end=" ")

    if student_Grade:
        if student_name != "Unknown":
            print("This Is Your Score Table:")
        for subject, grade in student_Grade.items():
            print(f"{subject} => {grade}")
    else:
        if student_name == "Unknown":
            print("No Have Data To Show")
        else:
            print("You Have No Scores To Show")
get_people_scores("Osama", Math=90, Science=80, Language=70)
get_people_scores("Mahmoud", Logic=70, Problems=60)
get_people_scores(Logic=70, Problems=60)
get_people_scores("Ahmed")
get_people_scores()

#03
#قم بعمل ال Dictionary الذي يحتوي على البيانات التالية
#قم بعمل ال Function المناسبة التي تخرج جميع المخرجات الموجودة في الأمثلة التالية
#إذا لم يتم كتابة الإسم لا تظهر السطر الترحيبي الأول
#إذا لم يكن لديه مهارات قم بإظهار رسالة تفيد أنه لا يوجد لديه Score كما في المثال
score = {
    "Math" : 90,
    "Science" : 80,
    "Language" : 70
}

def get_the_scores(student_name = "Unknown",**scores_list):
    name = student_name.strip().capitalize()
    if student_name != "Unknown":
        if scores_list:
            print(f"Hello {name} This Is Your Score Table:")
            for subject,grade in scores_list.items():
                print(f"{subject} => {grade}")
        else:
            print(f"Hello {name} You Have No Scores To Show")
    else:
         if scores_list:
            for subject,grade in scores_list.items():
                print(f"{subject} => {grade}")
         else:
             print("No Data Was Entered To Show.")
get_the_scores("Osama", **score)
print("#"*30)
get_the_scores("Osama")
print("#"*30)
get_the_scores(**score)
print("#"*30)
get_the_scores()