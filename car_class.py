class Car:
    def _init_(self, brand, year):
        self.brand = brand
        self.year = year

    # method (behavior)
    def show_details(self):
        print("Brand:", self.brand)
        print("Year:", self.year)

# creating objects (instances of the class)
car1 = Car("Toyota", 2020)
car2 = Car("BMW", 2023)

# accessing object methods
car1.show_details()
print("-----")
car2.show_details()