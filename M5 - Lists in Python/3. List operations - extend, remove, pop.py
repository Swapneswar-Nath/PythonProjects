# Few more fuction of list :-
# extend()
# remove()
# pop()

# extend()
# extend add elements at the end of the list, similar to attend.
# But in extend we can add multiple elements in list at a time.
fruits = ["apple", "banana", "cherry"]
print(fruits)
fruits.extend(["orange", "mango", "peach"])
print(fruits)

# remove()
# remove() fuction is used to remove/delete the element that are present in the list.
# syntax :- list.remove("element that to be deleted")
fruits = ["apple", "banana", "cherry", "mango", "peach", "peach"]
print(fruits)
fruits.remove("mango")
print(fruits)
# fruits.remove("orange")
# print(fruits)
fruits.remove("peach")
print(fruits)

# pop()
# pop() function is used to delete/remove the elements by using their index number
# at which the value need to be deleted/remove instead using the element value.
# In pop() function, if index number is not present then it will remove the last elements/ -1 index(default behavior) from the list.
# syntax :- list.pop("index number at which the value will be deleted/remove")
fruits = ["apple", "banana", "cherry"]
print(fruits)
# fruits.pop(2)
# print(fruits)
# fruits.pop("banana")
# print(fruits)
fruits.pop()
print(fruits)
