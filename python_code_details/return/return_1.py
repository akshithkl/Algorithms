def greet(name):
    if name == "":
        print("No name given")
        return  # exit function
    print("Hello", name)

greet("")      # Output: No name given
greet("Akshi") # Output: Hello Akshi

# 1. Only return – no value