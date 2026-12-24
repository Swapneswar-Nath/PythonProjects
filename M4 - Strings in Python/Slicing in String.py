#  **Slicing in integer**
# Syntax of Indexing: string[index]
# String of Slicing: string[Start:End]
# Syntax of Slicing by Step: string[Start:End:Step]

# Start: Starting index at which the slicing operation starts.
# End: Ending index at which the slicing operation stop. Last is always excluded.
# Step: Its specifies the steps for the slicing.

#Case 1 (Slicing)
s1 = "Hello World"
print(s1[2:7])

#Case 2(Slicing by Start is blank)
S1 = ("Hello World")
print(S1[:9])

#Case 2(Slicing by End is blank)
S1 = ("Hello World")
print(S1[2:])

#Case 2(Slicing by Step)
S1 = ("Hello World")
print(S1[2:9:1])

#Case 2(Slicing by Step)
S1 = ("Hello World")
print(S1[2:16:3])


