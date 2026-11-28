

class Node:
    def __init__(self, val):
        self.value = val
        self.next = None

class Wrapper:
    def __init__(self, node):
        self.data = node

# Create a Node object
node1 = Node(10)

# Wrap it
wrapper = Wrapper(node1)

# Access the value
print(wrapper.data.value)  # Output: 10
