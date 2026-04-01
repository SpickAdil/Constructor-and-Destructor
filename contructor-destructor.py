class employee:

    def __init__(self, name):
        self.name = name

    def __del__(self):
        print("Destructor has been called, employee has been deleted")

Manager = employee("Nick")

print("The name of the new Manager is",Manager.name)

obj = employee("John")
del obj