a = [1,2,3]
b = a

print("Ref 1.a:-",a)
print("Ref 1.b:-",b)

a = [4,5,6]

print("Ref 2.a:-",a)
print("Ref 2.b:-",b)

a[0] = 33

print("Ref 3.a",a)
print("Ref 3.b",b)

l1 = [4,5,6]
l2 = l1

print("Ref 1.l1:-",l1)
print("Ref 1.l2:-",l2)

l1[0] = 50

print("Ref 2.l1:-",l1)
print("Ref 2.l2:-",l2)

p1 = [1,2,3]
p2 = p1
p2 = [1,2,3]

print("Ref 1.p1:-",p1)
print("Ref 1.p2:-",p2)

p1[0] = 55
print("Ref 2.p1:-",p1)
print("Ref 2.p2:-",p2)

h1 = [1,2,3]
h2 = h1[:]  # Make a copy of h1

print("Ref 1.h1",h1)
print("Ref 1.h2",h2)

h1[0] = 55

print("Ref 2.h1",h1)
print("Ref 2.h2",h2)

m = [1,2,3]
n = m

print(m == n)  # Check values.
print(m is n)  # Check memory reference

m = [1,2,3]

print(m == n)
print(m is n)