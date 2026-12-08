#format: from [file name] import [class name]
from Notes import Person

# #calls the things from the other file, which is called Person.py, and creates an object of the class Person, basically it copies the things from the Person class
# person1 = Person()
# #dot operator is used to access the method of the object from the Person class
# person1.say_hello()

person1 = Person("Topo", 17, "67", "Dragon Ball Z", "Black")
person1.introduce()
person2 = Person("Jason", 17, "HUSS HUSS", "AOT", "Black")
person2.introduce()
