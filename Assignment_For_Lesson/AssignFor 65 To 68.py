#01
#قم بإنشاء مجلد بإسم Python على سطح المكتب ثم إنشيء بداخله ملف بإسم assign.py ثم قم بفتحه
#قم بإنشاء 50 Text بإسم txt1 و txt2 و txt3 حتى txt50 داخل المجلد Python بطريقة برمجية
#قم بكتابة جملة Elzero Web School => {File Number} ومكان File Number أكتب رقم الملف
#تأكد أن الملف رقم 25 بإسم تقوم بتسميته special-text ويكون فارغ بدون أي كتابة داخله
#في السطر الأول قم بطباعة ال Current Working Directory
#في السطر الثاني قم بطباعة المسار الموجود فيه الملف حاليا
#في السطر الثالث قم بطباعة إسم الملف المفتوح حاليا
#في السطر الرابع قم بطباعة مجموع الملفات الموجودة داخل المجلد Python


# import os
# from pathlib import Path

# path = Path(os.path.dirname(os.path.abspath(__file__)))
# name = os.path.basename(__file__)

# for i in range(1, 51):
#     if i == 25:
#         file_Name = "special-text.txt"
#         file_path = path / Path(file_Name)
#         file_path.touch(exist_ok=True)


#     else:
#         file_Name = f"txt{i}.txt"
#         file_path = path / Path(file_Name)
#         file_path.write_text(f"Elzero Web School => {i}\n", encoding="utf-8")

# print(f"Current Working Directory: {os.getcwd()}")# السطر الأول
# print(f"File Path: {path}")# السطر الثاني
# print(f"File Name: {name}")# السطر الثالث
# print(f"Total Files in Folder: {len(list(path.glob('*')))}")# السطر الرابع
# print("-" * 50) 

#02
#قم بالتكملة على ما سبق في التكليف الأول
#قم بفتح الملف txt1.txt
#إترك السطر الأول كما هو والمكتوب فيه Elzero Web School => 1
#من بداية السطر الثاني قم بكتابة Appended => Elzero Web School خمسون مرة كل واحدة على سطر مختلف

# import os 
# from pathlib import Path

# for i in range(0,51):
#     if i == 0:
#         myFile = open(r"C:\Users\elata\OneDrive\Desktop\Python\txt1.txt","w")#Absolute Path
#         myFile.write(f"Elzero Web School => {i}\n")

#     else:
#         myFile = open(r"C:\Users\elata\OneDrive\Desktop\Python\txt1.txt","a")
#         myFile.write(f"-{i} Appended => Elzero Web School\n")



#03
#قم بالتكملة على ما سبق في التكليف الأول
#قم بفتح الملف txt1.txt
#في السطر الأول قم بطباعة عدد الأسطر الموجودة داخل الملف
#في السطر الثاني قم بحساب عدد الكلمات الموجودة في الملف
#في الصف الثالث قم بطباعة عدد ال Characters الموجودة في الملف
#في السطر الرابع قم بطباعة كم عدد المرات التي وجد فيها الحرف “l”


import os
from pathlib import Path

myFile = open(r"C:\Users\elata\OneDrive\Desktop\Python\txt1.txt","r")

lines = myFile.readlines()
num_lines = len(lines)
print(f"Number Of Lines Is => {num_lines}")

num_words = 0
num_char  = 0
num_l     = 0
for line in lines:
    line = line.rstrip("\n")
    num_words += len(line.split())
    in_word = False
    for char in line:
        if char != " ":
            num_char +=1
        if char == "l" or char == "L":
            num_l +=1

        # if char != " " and not in_word: # دي لو انت مش عايز تستخدم  Built in function
        #     num_words +=1
        #     in_word =True
        # elif char == " ":
        #     in_word = False

print(f"Number Of Words Is => {num_words}")
print(f"Number Of Char Is => {num_char}")
print(f"Number Of \"l\" Char Is => {num_l}")

myFile.close()


#04
#قم بالتكملة على ما سبق في التكليف الأول
#بطريقة برمجية وبواسطة ال Loop قم بحذف آخر عشر ملفات txt
#بعد إتمام العملية السابقة بنجاح سيكون آخر ملف عندك إسمه txt40.txt

import os
from pathlib import Path


folder = Path("C:/Users/elata/OneDrive/Desktop/Python")

for i in range(41, 51):
    file_path = folder / f"txt{i}.txt"
    if file_path.exists():  # نتأكد من وجود الملف قبل الحذف
        os.remove(file_path)
        print(f"{file_path.name} removed")
    else:
        print(f"{file_path.name} does not exist")

# for i in range(41,51):
#     file_path = fr"C:\Users\elata\OneDrive\Desktop\Python\txt{i}.txt"
#     #file_path = Path(file_path)
#     os.remove(file_path)