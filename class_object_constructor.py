class Animal:
    def __init__(self,name, sound):
        self.name = name
        self.sound = sound
        
        
    def speak(self):
            return f"{self.name} says {self.sound}"
        
        
dog = Animal("dog", "woof")
cat = Animal("cat", "meow")

print(cat.speak())
print(dog.speak())