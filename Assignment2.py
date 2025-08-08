my_list = []
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)
print(f'Initial list after appending : {my_list}')
my_list[1] = 15
print(f'List after changing value in second position : {my_list}')
second_list = [50, 60, 70]
my_list.extend(second_list)
print(f'List after extending into another list : {my_list}')
del my_list[-1]
print(f'List after deleting the element in last position : {my_list}')
my_list.sort()
print(f'List in Ascending order : {my_list}')
index = my_list.index(30)
print(f'The index of number 30 is {index}')