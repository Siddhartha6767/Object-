# # Encapsulation
# object wa variable lai private
# data attributes ra mothods functions: access or modify garna nasakos bhanera

# vehicle::
# move()
# brake()
# accelerate()
# speed()
# engine status()
# temperature()
# fuel()
# car.tempertaure += 36 degree

# bank atm

# withdraw
# deposit
# check balance

# atm.balance += 100000


# class BankAccount:
#     def __init__(self, owner, balance):
#         self.owner = owner
#         self.balance = balance


# account = BankAccount("Ram", 5000)
# account.balance = -9000
# account.balance = "hello"
# print(account.balance)


# class BankAccount:
#     def __init__(self, owner, balance):
#         self.owner = owner
#         self.__balance = balance

#     def deposit(self, amount):
#         self.__balance += amount

#     def withdraw(self, amount):
#         if amount > self.__balance:
#             print("insufficient balance")
#             return
#         self.__balance -= amount

#     def check_balance(self):
#         return self.__balance


# account = BankAccount("Ram", 5000)
# account.deposit(1000)
# # account.withdraw(3000)
# # account.__balance += 4000
# print(account.check_balance())

# _var = protected
# __var = private:nAME MANGLING


# class Student:
#     def __init__(self, marks):
#         self.marks = marks

#     def set_marks(self, marks):
#         if 0 <= marks <= 100:
#             self.marks = marks
#         else:
#             print("Invalid marks")

#     def get_marks(self):
#         return self.marks


# s1 = Student(95)
# # s1.set_marks(95)
# # s1.set_marks(500)
# # s1.get_marks(500)
# print(s1.get_marks())

# # protected
# _var


class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self._balance = balance

    def deposit(self, amount):
        self._balance += amount

    def withdraw(self, amount):
        if amount > self._balance:
            print("insufficient balance")
            return
        self._balance -= amount

    def check_balance(self):
        return self._balance


account = BankAccount("Ram", 5000)
account.deposit(1000)
# account.withdraw(3000)
account._balance += 4000
print(account.check_balance())