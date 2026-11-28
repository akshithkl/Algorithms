class Engine:
    def __init__(self, horsepower):
        self.horsepower = horsepower

class Car:
    def __init__(self, brand, engine):
        self.brand = brand
        self.engine = engine

e = Engine(120)
c = Car("Honda", e)

print(c.brand)                 # Honda
print(c.engine.horsepower)    # 120
