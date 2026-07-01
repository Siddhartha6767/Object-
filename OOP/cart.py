class Cart:
  def __init__(self):
    self.items_in_cart = []

  def add_product(self,product,quantity):
    self.items_in_cart.append(
      {"product":product,
       "quantity":quantity}
       )

  def show_cart(self):
    for item in self.items_in_cart:
      product = item["product"]
      quantity = item["quantity"]
      print(product.name,"X",quantity,"=",product.price*quantity)
  
