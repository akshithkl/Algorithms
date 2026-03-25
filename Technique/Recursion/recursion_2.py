def print_list(list, index = 0):
    if index == len(list):
        return
    print(list[index])
    print_list(list, index + 1)
    print(index)
    

fruits = ["Apple", "Litchi", "banana"]
print_list(fruits)
    