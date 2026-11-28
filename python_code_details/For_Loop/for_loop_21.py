name_stack = []
id_stack = []

length = int(input("Enter the number of entries: "))
for i in range(length):
    id_number = int(input("Enter an ID number: "))
    name = str(input("Enter a name: "))
    
    name_stack.append(name)
    id_stack.append(id_number)


print("ID numbers in stack:", id_stack)
print("Names in stack:", name_stack)