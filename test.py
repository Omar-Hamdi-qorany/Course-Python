import arabic_reshaper
from bidi.algorithm import get_display
# دالة لإعادة ترتيب النص العربي بشكل صحيح
def rtl_text(text):
    reshaped_text = arabic_reshaper.reshape(text)
    return get_display(reshaped_text) 

print(rtl_text("  مرحبا بكم في عالم الدشاش "))
print(rtl_text('هذا الجزء يغطى اول 10 دروس من سلسله الزيرو'))
print('='*50)

# 2. التعامل مع المتغيرات
name = input("enter your name :")
age = int(input("enter your age :"))
city = input("enter your city : ")

print(f"\nWelecome {name} ,your age is : {age}, and you live :  {city}.")

# 3. اeلتعامل مع النصوص
sentence = input("\nEnter your favorite sentence: ")
print("\nSentence in capital letters:", sentence.upper())
print("\nSentence in lowercase  letters:", sentence.lower())
print("Number of characters in a sentence:", len(sentence))

# 4. التعامل مع الأرقام
num1 = float(input("\nEnter the first number: "))
num2 = float(input("\nEnter the second number: "))

print("\nThe results of the calculations for the two numbers:")
print(f"\n1-The result addition of two numbers: {num1 + num2}")
print(f"\n2-The result subtract two numbers: {num1 - num2}")
print(f"\n3-The result multiply two numbers: {num1 * num2}")
print(f"\n4-The result of the division is two numbers: {num1 / num2 if num2 != 0 else 'Undefined (divide by zero)'}")

# 5. التعامل مع القوائم
fav_countries = ["Egypt", "Saudi Arabia", "The UAE", "Jordan", "Morocco"]
print("\nYour favorite countries:", fav_countries)

new_country = input("Enter another country you like: ")
fav_countries.append(new_country)
print("After adding:", fav_countries)

fav_countries.pop()  # إزالة آخر دولة مضافة
print("After deletion:", fav_countries)

# 6. التعامل مع المجموعات (Sets)
my_hobbies = {"Reading", "Programming", "Football"}
friend_hobbies = {"Football", "The drawing", "Photography"}
#intersection دي مكتبه جاهزه لعمل دمج بين الاشياء المشتركه
common_hobbies = my_hobbies.intersection(friend_hobbies)
print("\nCommon hobbies between you and your friend:", common_hobbies)

# 7. التعامل مع القواميس (Dictionaries)
friends_ages = {
    "Ahmed": 25,
    "Khaled": 23,
    "Sarah": 22
}

print("\nFriends ages:", friends_ages)

new_friend = input("Enter the name of a new friend: ")
new_age = int(input(f"Enter your friend's age:{new_friend}: "))
friends_ages[new_friend] = new_age

print("After adding:", friends_ages)







