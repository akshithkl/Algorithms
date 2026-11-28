def fibonassi(a):
    if a <= 1:
        return a
    else:
        return fibonassi(a - 1) + fibonassi(a - 2)
print(fibonassi(6))
