''' Using a thrid variable'''

a = 10
b = 20

temp = a
a = b
b = temp
print(f"{a} {b}")

''' Using arithmetic operations'''
a = a+b
b = a - b
a = a - b
print(f"{a} {b}")

''' Using XOR Op'''
a = a^b
b = a^b
a = a^b
print(f"{a} {b}")

'''Using built-in method'''
def swap(a, b):
    return b, a

a = 10
b = 20
a, b = swap(a, b)
print(a, b)


