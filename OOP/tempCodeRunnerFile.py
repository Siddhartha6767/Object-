

# *args = arguments

# **kwargs = keyword arguments


# *args= *addition
# var args

# {name : "sid"}  === dict
# (args) = tuple


# def add(a, b):
#     return a + b


# print(add(6, 4, 7, 8, 9))


# def add(*args):
#     print(sum(args))


# add(6, 4, 7, 8, 9)


# def add(*args):
#     total = 0

#     for num in args:
#         total += num
#     print(total)


# add(697, 454, 745, 812, 945)


# def person(**kwargs):
#     print(type(kwargs))


# person(name="sid", age=15, grade=11, city="kathmandu")


# def person(**kwargs):
#     for key, value in kwargs.items():
#         print(key, "=", value)


# person(name="sid", age=15, grade=11, city="kathmandu")


# def user(*args, **kwargs):
#     print("args:::", args)
#     print("kwargs:::", kwargs)


# user(45, 78, 98, name="sidd", age=15, location="baneshwor")


# num = [1, 2, 4, 6, 8, 6, 4]

# print(*num)


# items list :customer name , PayMent


# def checkout(*product, **details):
#     print("product:")
#     for i in product:
#         print("-", i)
#     print("costumer::")
#     for key, value in details.items():
#         print(key, ":::", value)


# checkout(
#     "apple",
#     "laptop",
#     "razor",
#     "phone",
#     name="siddhartha",
#     payment="cod",
#     location="baneshwor-salesberry",
#     contact=9876789876,
# )


# siddhatrah= ibdb = all subject
# subodh = 1

# kwargs


# class Student:
#     def __init__(
#         self,
#         name,
#         *subjects,
#     🙁

#         self.subjects = subjects
#         self.name = name

#     def show_info(self):
#         print("Name:", self.name)
#         print("subjects:", self.subjects)


# stud = Student(
#     "siddhartha",
#     "math",
#     "science",
#     "social",
# )

# stud.show_info()

# name:siddhartha
# subjects:(math,science,social)


# class Student:
#     def __init__(self, *args, **kwargs):
#         self.args = args
#         self.kwargs = kwargs

#     def show(self):
#         for key, value in self.kwargs.items():
#             print(key, ":", value)
#         print("subjects:", self.args)


# stud = Student(
#     "math",
#     "science",
#     "social",
#     name="sidd",
#     age=15,
#     grade=11,
#     city="kathmandu",
#     rollno=87,
#     section="A",
# )

# stud.show()

class product_store:
    products = []

    def __init__(self, product_id, avi, name):
        self.product_id = product_id
        self.avi = avi
        self.name = name

        product_store.products.append(self)

    def __str__(self):
        status = "Available" if self.avi else "Not Available"
        return f"{self.product_id} | {self.name} - {status}"


class customer:
    def __init__(self, customer_id, **order):
        self.customer_id = customer_id
        self.order = order

    def show_info(self):
        for key, value in self.order.items():
            found = False

            for p in product_store.products:
                if p.name == key:
                    found = True

                    if p.avi:
                        print(f"Product: {p.name} | Amount: {value}")
                    else:
                        print(f"Product: {p.name} is not available")
                    break

            if not found:
                print(f"Product: {key} is not found in the store")


product_store(1, True, "Laptop")
product_store(2, False, "Phone")
product_store(3, True, "Charger")

c1 = customer(
    customer_id=101,
    Laptop=2,
    Charger=1,
    Phone=3,
    bread=4
)

c1.show_info()
     


     
    


      
      
  




            





    

    


    