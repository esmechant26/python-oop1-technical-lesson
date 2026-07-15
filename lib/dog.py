class Dog:
    def __init__(self, name, breed, age, last_checkup = None):
        self.name = name
        self.breed = breed
        self.age = age
        self.last_checkup = last_checkup
    def checkup(self, date):
        print(f"Checking up with {self.name} on {date}")
        self.last_checkup = date
    def birthday_celebration(self):
        self.age += 1
        print(f"{self.name} is turning {self.age}")

    # fido.age
    def get_age(self):
        return self.age
    # fido.age = 10
    def set_age(self, value):
        if type(value) is int and 0 <= value:
            self._age = value
        else: 
            print ("Not valid age")

    age = property (get_age, set_age)

balto = Dog("Balto", "Husky", "Not an age")
steele = Dog("Steele", "Husky", -10)

fido = Dog("Fido", "husky", 3, "03/23/22")
clifford = Dog(
    name = "Clifford",
    age = 2,
    breed = "big red"
)

# print(fido.age)
# fido.birthday_celebration()
# print(fido.age)

# print(clifford.last_checkup)
# clifford.checkup("10/22/22")
# print(clifford.last_checkup)