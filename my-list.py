#create an empty list
my_list =[]
#Appemd elements
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)
#insert 15 at the second position(index 1)
my_list.insert(1,15)
#Extend the list with 50,60,70
my_list.extend([50,60,70])
#Remove the last element
my_list.pop()
#sort the list in ascending order
my_list.sort()
#find and print the value of index 30
index_of_30 = my_list.index(30)
#print the final list
print("final list:",my_list)