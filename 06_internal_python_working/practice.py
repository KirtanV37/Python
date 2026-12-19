# 1

word = "chai"
letters = ["c","h","a","i"]
letters[0] = "C"
# word[0] = "C"

# 2

items = [123,["a","b","c"],3.14]
print(len(items))
print(items[-2][1])

# 3

a = [10,20,30]
b = a
a = "chai"
a = [10,20,30]
a[0] = 99

print(a)
print(b)

# 4

x = [4,5,6]
y = x
y.append(7)

print(x == y)
print(x is y)

# 5

grid1 = [[1,2],[3,4]]
grid2 = grid1[:]
grid2[0] = [9,9]
grid2[1][0] = 88

print(grid2)
print(grid1)

# 6

name = 'masala'
sub = name[1:4]

print(name)
print(sub)
print(dir(name))