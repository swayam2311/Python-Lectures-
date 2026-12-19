class Student:
    def __init__(self, name, cgpa) :
        self.name = name
        self.cgpa = cgpa

stu1 = Student("Rahul", 9.0)
stu2 = Student("Urvashi", 8.4)
stu3 = Student("Shradha", 9.2)

print(stu1.cgpa)
print(stu2.name)
print(stu3.name)

class Laptop:
    storage_type = "ssd"

    def __init__(self, RAM, storage):
        self.RAM = RAM
        self.storage = storage

    @classmethod
    def get_storage_type(cls):
        print(f"storage type = {cls.storage_type} {cls.RAM}")

    def get_info(self): #Instance methods
        print(f"laptop has {self.RAM} RAM & {self.storage} {self.storage_type}")

    @staticmethod
    def calc_discount(price, discount):
        final_price = price - (discount * price / 100)
        print(f"discounted price = {final_price}")

L1 = Laptop("16gb", "512gb")

L1.calc_discount(40_000, 10)

class Product:
    count = 0

    def __init__(self, name, price):
        self.name = name
        self.price = price
        Product.count += 1

    def get_info(self):
        print(f"product name = {self.name} and price = {self.price}")

    @classmethod
    def get_count(cls):
        print(f"total number of products = {cls.count}")

    @staticmethod
    def calc_discount(price, discount):
        final_price =   price - (discount * price / 100)
        print(f"The discounted price is {final_price}")

p1 = Product("Laptop", 40_000)
p2 = Product("Mobile", 20_000)
p3 = Product("pen", 10)

p1.calc_discount(40_000, 10)