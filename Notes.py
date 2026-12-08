class Person:
    ##i'll come back to it, it's so the program doesn't complain
    #pass

    #constructor will always run as soon as an object is created, it is used to initialize the attributes of the class, and it is a special method that is called when an object is created, it is defined by using the __init__ method, and it can take parameters to initialize the attributes of the class
    def __init__(self, name, age, fav_meme, fav_show, hair_color):
        self.name = name
        self.age = age
        self.fav_meme = fav_meme
        self.fav_show = fav_show
        self.hair_color = hair_color
        print("We created a person object!")

    #self parameter is for the computer to know what object is calling the method
    def say_hello(self):
        print("HOLA!!!!")

    #method
    def introduce(self):
        #self.name is used because it'll use whatever was stored in the object
        print(f"Hello, my name is {self.name}")
        print(f"I am {self.age} years old")
        print(f"My favorite meme is {self.fav_meme}")
        print(f"My favorite show is {self.fav_show}")
        print(f"My hair color is {self.hair_color}")

        







