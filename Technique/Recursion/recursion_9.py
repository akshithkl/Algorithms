def greet(i ):
    
    print(f"Hello Word {i}")
    i += 1
    if i == 10:
        return
    greet(i)
greet(1)
