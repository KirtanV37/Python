tea_varities = ['Masala','Herbal','Green','Oolong']
print(tea_varities)

print(tea_varities[0])

tea_varities[1:2] = "White"

print(tea_varities)

tea_varities[1:6] = ["white"]
print(tea_varities)

print(tea_varities[1:3])

tea_varities[1:4] = ["A","B"]
print(tea_varities)

tea_varities[1:1] = ["test","test"]
print(tea_varities)

tea_varities[1:3] = []
print(tea_varities)

# Loops
for i in tea_varities:
    print(i,end="-")

# Conditional
if "Oolong" in tea_varities:
    print("Yes")
else:
    print("No")

# Methods:- append, pop, remove, insert, copy, 

tea_varities_copy = tea_varities.copy()

print(tea_varities_copy == tea_varities)
print(tea_varities_copy is tea_varities)

# List comprehension.

print(range(10))
print(range(1,10))

squared_numbers = [x**2 for x in range(1,10)]
print(squared_numbers)