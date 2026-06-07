class Dog:

    def __init__(self, color):
        self.color = color 
        
    def roll_over(self):
        print("I'm rolling")

hojat_dog = Dog("Green")
#hojat_dog.color = "green"

ario_dog = Dog("Blue")
#ario_dog.color = "blue"
print(hojat_dog.color)
print(ario_dog.color)