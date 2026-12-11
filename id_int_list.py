a = 10
b = 10
print(id(a))
print(id(b))   #Python will use same id for a and b

a = [10]
b = [10]
print(id(a))
print(id(b))   #Python will use different id for a and b