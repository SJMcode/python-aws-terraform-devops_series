import sys
my_list = ["Safir", 39, "Developer", 178, 95, "Indian",["Python", "Java", "C++"]]
# CRUD operations on list
# Create

my_list.append("New Item")

# Read

# print(my_list[0])

# Update

my_list[0] = "Alice"
# print(my_list[0])
# print(my_list[-1])
# print(my_list[::-1])

# Delete
my_list.remove("New Item")

# print(my_list)

# print(sys.getrefcount(1))

# operations on list append | pop | insert | extend

fruits = ['apple', 'banana']
ex_fruits = ['dragon', 'berries']
fruits.append('grapes')
fruits.pop()
fruits.insert(0, 'pineapple')
fruits.extend(ex_fruits)
fruits.append('berries')
print(fruits)
print(20*'--')
# Tuple index and count -> immutable
print('fruits1')
print(20*'--')
fruits1 = tuple(fruits)
print(fruits1.count('berries'))
print(fruits1)


# Set -> unordered and unique

print("fruits2")
print(20*'--')
fruits2 = set(fruits)
print(fruits2)

# common operation in set union, difference, symmetric_difference

print(20*'--')
fruits1 = set(fruits1)
fruits1.add('gooseberry')
symm_diff = fruits1.symmetric_difference(fruits2)
print(symm_diff)


