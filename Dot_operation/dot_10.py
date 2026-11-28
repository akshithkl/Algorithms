class Sol:
    def __init__(self, data, box):
        self.data = data
        self.box = box

    def count(self, other):
        return other.data  # accessing 'data' of another Sol object

# create instances
obj1 = Sol('net1', 'a1')
obj2 = Sol('net2', 'a2')
obj3 = Sol('net3', 'a3')
obj4 = Sol('net4', 'a4')

# call method
print(obj1.count(obj4))  # Output: net4
