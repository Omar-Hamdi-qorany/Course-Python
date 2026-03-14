#01
a,b,c = 10,100.5,10+5j
print(f"{type(a)}\n{type(b)}\n{type(c)}")

#02
complexx = 1+2j
print(f"Imaginary Part Here = {complexx.imag}\nReal Part Here = {complexx.real}")

#03
num = 10
x = float(num)
print("{:.10f}".format(x))
#or
print(f"{float(num):.10f}")
#or
print("{:.10f}".format(float(num)))

#04
n = 159.650
z = int(n)
print("{:d}".format(z))
print(type(z))

#or
print(f"{int(n)}")
print(type(int(n)))
#or
print("{:d}".format(int(n)))
print(type(int(n)))

#05
Q = 100-115
W = 50*30
E = 21%4
R = 110/11
T = 97//20
print(f"{Q}\n{W}\n{E}\n{int(R)}\n{T}")



