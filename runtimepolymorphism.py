class animal:
    def speak(self):
        return "Animal speaks"
    print("Animal speaks")
class dog(animal):
    def speak(self):
        return "Dog barks"
    print("Dog barks")
class cat(animal):
    def speak(self):
        return "Cat meows"
    print("Cat meows")
    
a=animal()
d=dog()
c=cat()

a.speak()
d.speak()
c.speak()