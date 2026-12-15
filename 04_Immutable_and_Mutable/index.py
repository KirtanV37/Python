print("Immutablility")

x = 10
y = x

print("Old x:-", x) # 10
print("Old y:-",y) # 10

x = 15
print("New x:-",x) # 15
print("New y:-",y) # 10

print("Mutability")
x1 = [1,2,3,4,5]
y1 = x1
x1[0] = 99
print("x1:-",x1)
print("y1:-",y1)