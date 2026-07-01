from OOP.product import Product
from OOP.customer import Customer
from OOP.cart import Cart
from OOP.order import Order



# Products
p1 = Product(1, "Laptop", 80000)
p2 = Product(2, "Mouse", 1500)
p3 = Product(3, "Keyboard", 3500)

# Customer
c1 = Customer(101, "Sidboi")

# Cart
cart = Cart()

cart.add_product(p1, 1)
cart.add_product(p2, 2)
cart.add_product(p3, 1)

# Order
o1 = Order(1001, c1, cart)

# Display Order
o1.display_order()