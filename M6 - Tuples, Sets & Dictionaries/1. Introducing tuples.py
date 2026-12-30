# ---------Tuple---------

# Tuples are very similar to list. Tuples are comma, separated elements enclosed with bracket().
# In list, we enclosed the elements in the square brackets but in tuple elements are enclosed with round brackets or parenthesis.
# Example of tuple :- (item1, item2, ....).
# It is a sequence or group of item as a collection.
# Tuple can store elements of any datatype. Also, tuple it's self can be element of tuple and list also can be element of tuple.
# Here, the main feature of a tuple is that it is immutable, which means we cannot modify, add, extend, delete any element. so, in tuple the elements are fixed.
# It is used basically when data/elements should remain unchanged.

t1 = (10, 1.5, True, "JAVA", [1,5,5.5], (4,"Python", 7.9))
print(type(t1))
print(t1)
print(len(t1))
print(len(t1))

# Accessing items of a tuple - index
print(t1[3])
print(t1[-1])

# How to create a tuple
t2 = 10, 20, 30, 40                      # Hence, without round brackets or parenthesis it is also called as tuple. So, bracket/Parenthesis are optional.
print(t2)
print(type(t2))


# Convert list to tuple
t3 = [10,20,30]
print(t3, type(t3))
l1 = tuple(t3)
print(l1, type(l1))
print(t3, type(t3))

# Convert tuple to list
fruits = ("apple", "banana", "cherry")
print(fruits, type(fruits))
l2 = list(fruits)
print(l2, type(l2))
print(fruits, type(fruits))
fruits = list(fruits)              # In this the "fruits" will be overwritten or reassignment.
print(fruits, type(fruits))

