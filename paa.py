class Parrot:
    species = "bird"

    def __init__(self,name,age):
        self.name = name
        self.age = age

    def sing(self,song):
        print(self.name , "is singing", song)

blu = Parrot("blu",19)
woo = Parrot("woo",15)

print("blu is a {}".format(blu.species))
print("woo is a {}".format(woo.species))

print("{} is {} years old".format(blu.name , blu.age))
print("{} is {} years old".format(woo.name , woo.age))

blu.sing("Blue")
woo.sing("T.N.T")