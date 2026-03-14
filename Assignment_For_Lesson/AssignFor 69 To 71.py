#01
#قم بكتابة ال Code التالي لتختبر نفسك ولا تقم بعمل Run له
#بعد آخر سطر في ال Code قم بكتابة تعليق يحتوي على ال Output الذي سيخرج من وجهة نظرك
#بعدها قم بعمل Run لترى النتيجة الخاصة بك سليمة أم لا
#قم بوضع تعليق قبل كل سطر من الأسطر الموجودة في ال Code لتشرح كيف ظهرت هذه النتيجة

values = (0, 1, 2)

if any(values): # هنا بيعمل فحص ان اي عنصر من ال ال tuple يكون ب true هيدخل في الشرط

  my_var = 0 # هنا عمل متغير و قيمته  = 0 والخطوه دي مش هتم غير لو الشرط اتحقق 

my_list = [True, 1,  1, ["A", "B"], 10.5, my_var] # هنا وضع المغير الي عرفناه في الشرط السابق 

if all(my_list[:4]) or all(my_list[:6]) or all(my_list[:]): # هنا بيعمل فحص للقائمه الي فوق لازم كل العناصر تكون ب true عشان يتحقق الشرط لو عنصر واحد ب false الشرط مش هيتحقق
  print("Good")

else:

  print("Bad")

#ال Output هيكون Good

#02
#ما هي قيمة v التي تجعل الطباعة تخرج الرقم 820
#v = ??
v = 40

my_range = list(range(v))#[0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,.....,39]

#sum(my_range, v) => 
print(sum(my_range, v) + pow(v, v, v))  # 820

#هنشرح عرفن ان ال v => 40 ازاى تمام تابع الخطوات 
#range(v) دا معناه ان الارقام الي عندي من 0 الي v-1 اذا my_range => [0,..,v-1]
#sum(my_range, v) => v*(v-1)/2 + v
#pow(v, v, v) => v**v %v = 0
# sum(my_range, v) + pow(v, v, v) => v*(v-1)/2 + v + 0 =>820 وحل المعادله 

#03
#ما هي قيمة المتغير n
#n = ??
n = 21

l = list(range(n)) # l = [0,..,n-1]

if round(sum(l) / n) == max(0, 3, 10, 2, -100, -23, 9):

  print("Good")

# Output => Good
#هنشرح الخطوات وهي التالي 
#range(n) => 0 الي n-1 
# sum(l) = n(n-1)/2 
# sum(l)/n = n(n-1)/2 * 1/n => n-1/2 = 10 => n-1 = 20 => n=21

#04
#قم بعمل Function تقوم بنفس آلية عمل ال all وقم بتسميتها my_all
#قم بعمل Function تقوم بنفس آلية عمل ال any وقم بتسميتها my_any
#قم بعمل Function تقوم بنفس آلية عمل ال min وقم بتسميتها my_min
#قم بعمل Function تقوم بنفس آلية عمل ال max وقم بتسميتها my_max
#تأكد ان my_min + my_max تقبل List أو Tuple

def my_all(iterable):    
    if isinstance(iterable, dict): #isinstance(object, classinfo)
        iterable = iterable.values()
    
    for item in iterable:
        if not item:
            return False
    return True


def my_any(iterable):
   
   if isinstance(iterable, dict): #isinstance(object, classinfo)
        iterable = iterable.values()
   for item in iterable:
      if item:
         return True
   return False

def my_min(iterable):
    iterator = iter(iterable) 
    try:
        temp = next(iterator) 
    except StopIteration:
        raise ValueError("my_min() arg is an empty sequence") 
    
    for item in iterator:
        if item < temp:
            temp = item
    return temp

def my_max(iterable):
    iterator = iter(iterable) 
    try:
        temp = next(iterator) 
    except StopIteration:
        raise ValueError("my_min() arg is an empty sequence") 
    
    for item in iterator:
        if item > temp:
            temp = item
    return temp



print(my_all([1, 2, 3])) # True
print(my_all([1, 2, 3, []])) # False

# my_any
print(my_any([0, 1, [], False])) # True
print(my_any([(), 0, False])) # False

# my_min
print(my_min([10, 100, -20, -100, 50])) # -100
print(my_min((10, 100, -20, -100, 50))) # -100

# my_max
print(my_max([10, 100, -20, -100, 50, 700])) # 700
print(my_max((10, 100, -20, -100, 50, 700))) # 700