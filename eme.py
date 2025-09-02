class Podrugam:
    def __init__(self,name,age):
        self.name = name
        self.age = age
    def __str__(self):
        return f'My friend is {self.name}'
e = Podrugam("Erbol",16)
print(e)