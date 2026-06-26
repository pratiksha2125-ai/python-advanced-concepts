class student:
    def __init__(self,name,marks,attendences):
        self.name=name
        self.marks=marks
        self.attendence=attendences
# __init__ use to intilize the object
    def calculate_grade(self):
        if self.marks>=90:
            return"A"
        elif self.marks>=75:
            return"B"
        else:
            return"C"
        
s1=student("Rohit",85,90)
s2=student("Hitesh",89,90)
print(s1.calculate_grade())
print(s2.name)

# self means current object
# inside of class defining a function it is known as method
