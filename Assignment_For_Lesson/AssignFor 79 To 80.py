#01
#قم بطباعة رسالة فيها عدد الأيام ما بين التاريخ التالي “2021, 6, 25” واليوم
#شاهد المثال لتفهم الفكرة
import datetime
date_now = datetime.datetime.now()
old_dat  = datetime.datetime(2021,6,25)
To_day   = datetime.datetime(2021,8,10)
my_BirthDay = datetime.datetime(2002,1,9)
print(f"Days From 2021-06-25 To 2021-08-10 Is => {(To_day - old_dat).days}.")
print(f"I Lived For {(date_now - my_BirthDay).days} Days.")


#02
#قم بطباعة التاريخ والوقت الخاص باليوم الحالي بأكثر من طريقة
Date_n = datetime.datetime.now()
#(%a,Sun),(%A,Sunday),(%d,08(day zero pad)), (%-d,8(day decimal)),(%b,Sep(month)),(%B,September),(%m,09(pad zero))
#(%-m,9(month decimal)),(%y,13),(%Y,2013),()
print(Date_n.strftime("%Y-%m-%d"))#"2021-08-10"
print(Date_n.strftime("%b %d, %Y"))#"Aug 10, 2021"
print(Date_n.strftime("%d-%b-%Y"))#"10 - Aug - 2021"
print(Date_n.strftime("%d/%b/%y"))#"10 / Aug / 21"
print(Date_n.strftime("%d/%B/%Y"))#"10 / August / 2021"
print(Date_n.strftime("%a, %d %B %Y"))#"Tue, 10 August 2021"