def A():
    print("A")
    return False

def B():
    print("B")
    return True

def C():
    print("C")
    return False

print(A() or B() or C())

#  see here if get True then immediatly return fuction, doent go to  another call