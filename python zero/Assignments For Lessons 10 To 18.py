#01
Name = "Omar"
Age = '24'
Country = "Egypt"

# "Hello 'Osama', How You Doing \ """ Your Age Is "38"" + And Your Country Is: Egypt

print('"Hello '+'\''+Name+'\' ,'+'How You Doing \\ """ Your Age Is "'+Age+'"" + And Your Country Is:'+Country)
#02
#"Hello 'Osama', How You Doing \
#""" Your Age Is "38"" +
#And Your Country Is: Egypt
print('"Hello '+'\''+Name+'\' ,'+'How You Doing \\ \n""" Your Age Is "'+Age+'"" +\n And Your Country Is: '+Country)
#03
name = 'Elzero'
print(name[1])
print(name[2])
print(name[-1])
#04
print(name[1:4])
print(name[0:5:2])
print(name[-2:-7:-2])
#05
_name = "#@#@Elzero#@#@"
print(_name.strip("#@"))

#06
a='7'
b='10'
c='111'
d='2222'

print(a.zfill(4))
print(b.zfill(4))
print(c.zfill(4))
print(d.zfill(4))

#07 rjust
# Needed Output
# @@@@@@@@@@@@@@@Osama
# @@@@@@@@Osama_Elzero
name_one = "Osama"
name_two = "Osama_Elzero"
print(name_one.rjust(20,'@'))
print(name_two.rjust(20,'@'))

#08
name_3 = "OSamA"
name_4 = "osaMA"

# Needed Output
print(name_3.swapcase()) # osAMa
print(name_4.swapcase()) # OSAma

#09
msg = "I Love Python And Although Love Elzero Web School"

# Needed Output
# 2
print(msg.count('Love'))

#10 position z
name_8 = "Elzero"

# Needed Output
# 2
print(name_8.find('z'))

#11 replace

misg = "I <3 Python And Although <3 Elzero Web School"
print(misg.replace('<3','Love',1))

# Needed Output
# I Love Python And Although <3 Elzero Web School

#12هنا هستبدل الي في الجمله كلها تمام
print(misg.replace('<3','Love'))

#13 formate new
namee = "Osama"
agee = 38
countryy = "Egypt"
print(f"My Name Is {namee}, And My Age Is {agee}, And My Country Is {countryy}")

# Needed Output Using f""
# My Name Is Osama, And My Age Is 38, And My Country Is Egypt

