
# Que - Manipulate data using lists and tuples for operations like sorting, slicing, and element swapping

import pandas as pd
my_list= [34, 23, 12, 45, 9, 1, 24]
tup_data = (34, 23, 12, 45, 9, 1, 24)
# Sorting
sorted_list = sorted(my_list)
sorted_tuple = sorted(tup_data)
print("Sorted List:", sorted_list)
print("Sorted Tuple:", sorted_tuple)

# Slicing
sliced_list = my_list[2:5]
sliced_tuple = tup_data[2:5]
print("Sliced List:", sliced_list)
print("Sliced Tuple:", sliced_tuple)
# Element Swapping
my_list[0], my_list[1] = my_list[1], my_list[0]
tup_data = list(tup_data)
tup_data[0], tup_data[1] = tup_data[1], tup_data[0]
tup_data = tuple(tup_data)
print("List after swapping:", my_list)
print("Tuple after swapping:", tup_data)





    