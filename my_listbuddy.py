my_list=[10,20,30,40]
#         0 1  2  3
print("Before Append:",my_list)
#using insert method
new_no=15
my_list.insert(1,new_no)
print("After inserting value 15:",my_list)
new_numbers=50,60,70
my_list.extend(new_numbers)
print("After extending:",my_list)
del my_list[-1]
print("After removing last element:",my_list)
my_list.sort()
print("Ascending order",my_list)
print(my_list.index(30))




