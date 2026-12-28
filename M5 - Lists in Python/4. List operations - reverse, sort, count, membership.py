# reverse()
# sort()
# count()
# membership operation

days_of_week = ["Mon", "Tue", "Wed", "Thur", "Fri", "Sat", "Sun"]
print(days_of_week)

#reverse() function
days_of_week.reverse()
print(days_of_week)

# sort() function
# Its sort the list into ascending order in by default.
nums = [1,4,9,2,5,18,10,3]
print(nums)
nums.sort()
print(nums)
nums.sort(reverse=True)
print(nums)

# count() function
numbers = [0,1,2,3,0,5,0,0,5,0,1,0]
print(f"The list is : {numbers}")
input_by_user = int(input("Enter a number to be counted from the above list : "))
a = numbers.count(input_by_user)
print(f"Then occurrence of \"{input_by_user}\" in the given list is {a}")

Courses = ["Python", "Java", "C++", "C#", "Python", "Ruby", "Python"]
print(f"The list of the courses is : {Courses}")
input_by_user = input("Pick a course to be counted from the above list : ")
a = Courses.count(input_by_user)
print(f"Then occurrence of \"{input_by_user}\" in the given list is {a}")

# Membership Operation
# in, not in - function

Courses = ["Python", "Java", "C++", "C#", "Python", "Ruby", "Python"]
print("Python" in Courses)
print("Python" not in Courses)
print("Javascript" in Courses)
print("Javascript" not in Courses)