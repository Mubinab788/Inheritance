#parent class
class dad:
    
    def __init__(self, eyes, aggressive):
        self.eyes = eyes
        self.aggressive = aggressive
        
    def display(self):
        print("Your eye colour is", self.eyes)
        print("You are aggressive", self.aggressive)
        
#child class
class son(dad):
    def __init__(self, name, age, eyes, aggressive):
        self.name = name
        self.age = age
        
        #invoking the __init__ of the parent class
        #to access its attributes
        super().__init__(eyes, aggressive)
        
#object creation
obj = son("Penguin", 8, "blue", True)

#calling method display
obj.display()