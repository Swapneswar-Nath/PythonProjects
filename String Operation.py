# Membership operation
# in :- Check any word or characters is present in the string.
# Then it will return output as boolean (True- is present/False- is not present)


s1 = "Python is easy and fast learning program"
print(s1)
print("Python" in s1)
print("p" in s1)
print("k" in s1)
print("z" in s1)
print()

# not in :- Check that word or charecter should not be present in the string. Its opposite of "in" operation
# Then it will return output as boolean (True- is not present/False- is present)

s2 = "Python is easy to understand"
print("java" not in s2)
print("l" not in s2)
print("understand" not in s2)
print("i" not in s2)
print()

# stip() Function
# The strip() method is used to removes any whitespace from the beginning or the end

print("python" == "python")
print("python " == "python")

s3 = "      Python   "
print(s3.strip() == "Python")
print()

# replace() Function
# The replace() method replaces a string with another string

s4 = "This is java program practise session."
print(s4)
print(s4.replace("java", "python"))
print(s4.replace("a","A"))   #It will replace all character
print(s4.replace("a","A",3))   # Giving count it will replace only 3 character


#Counting Substring from a string
#Count()
#Syntax:- string.count(substring)

s5= "We are learning python. python is fun."
s6= "python"
print(s5.count(s6))
print(f"Occurrences of \"{s6}\" in \"{s5}\" is {s5.count(s6)}")
s7= "learn"
print(s5.count(s7))
print(f"Occurrences of \"{s7}\" in \"{s5}\" is {s5.count(s7)}")


# Changeing cases of the string
# upper() - All the character will be capital of entire string.
# lower() - All the characters will be small letter of entire string.
# title() - All the first letter of a word will be capital letter(Camel Letter) of entire string.
# capitalize() - It only keeps first letters of entire sting as capital letter and all other characters become lower case

s8= "Python IS the EASy ProGRAmming LanGUAGE"
print(s8.upper())
print(s8.lower())
print(s8.title())
print(s8.capitalize())
print()

s9= "Python 3.15.1 IS the EASy ProGRAmming LanGUAGE" # The non-alphabetic characters will remain sam but the alphabetic will be change
print(s9.upper())
print(s9.lower())
print(s9.title())
print(s9.capitalize())
print()

#Starting and Ending of a string
# Its check the word or character that is started or ended in the string. If it correct then it will return true as output.
# startswith()
# endswith()
# syntax :- string.startswith(substring)
# syntax :- string.endswith(substring)

s10 = "Python is the most popular language"

#startswith()
print(s10.startswith("Python"))
print(s10.startswith("P"))
print(s10.startswith("thon"))
print(s10.startswith("Python is"))
print(s10.startswith("is the"))
print()

# Endswith()
print(s10.endswith("Python"))
print(s10.endswith("language"))
print(s10.endswith("age"))
print(s10.endswith("popular"))