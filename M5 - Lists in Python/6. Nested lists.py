# A nested list in Python is a list inside another list. It allows you to store multiple lists within a single list.

l1 = [1, 0.44, True, None, "Python", [10,3,5], 10]
print(len(l1))
print(l1[-2])
print(l1[-2][1])  #using chain indexing we can fetch inner list of list.
print("_________")
l2 = [2, 3, [0,3,4], [9,1], [8,7,3.4, [7,33,12,44],32], 99]
print(f"The main list is :- {l2}")                                                      # print the main list (l2)
print(f"Length of the main list is :- {len(l2)}")                                       # length of main list (l2)
print(f"Inner list of the list is :- {l2[4]}")                                          # print the inner list of list
print(f"Length of the inner list is :-{len(l2[4])}")                                    # print length of inner list
print(f"Inner list of the inner list of list is :- {l2[4][3]}")                         # print the inner list of inner list by chain indexing
print(f"Length of inner list of the inner list of list is :- {len(l2[4][3])}")          # print the length of inner list of inner list
print(f"Print the element of the inner list of the inner list is :- {l2[4][3][2]}")     # print the element of inner list of inner list
