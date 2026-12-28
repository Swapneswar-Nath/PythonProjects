#Slicing of list
l1 = [1,3,4,5,7,6,2,7,8]
print(len(l1))
print(l1[1:7:1])
print(l1[3:7:2])

# concatenation of list
l1 = [1,4,5,7,3,9]
l2 = [0,2,3,8]
print(l1 + l2)
print(l2 + l1)
print(l1[1:4:1] + l2[:3:2]) #Concatenation by slicing the list

# Repetition of list
# Elements are repeated and stored in a single list and give as output.
l1 = [1,4,7,9,2]
l2 = [3,5,8]
print(l1 * 3)

# append() function
# This function basically adds an item to the end of list.
# Syntax :- list.append(item)
fruits = ["apple", "banana", "cherry"]
print(fruits)
fruits.append("orange")
print(fruits) # Here "orange" fruit is add in the existing list without updating or creating another list as return.

# insert() function
# Adds an elements before the specified index
# Syntax :- list.insert(index, item)
fruits = ["apple", "banana", "cherry"]
fruits.insert(1, "orange")
print(fruits)