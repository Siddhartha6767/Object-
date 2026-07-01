class Order:
  def __init__(self,order_id,customer,cart):
    self.order_id = order_id
    self.customer = customer
    self.cart = cart

  def display_order(self):
    print("order id::",self.order_id)
    print("Customer::",self.customer.name)
    print("products::")
    total = 0

    for item in self.cart.items_in_cart:
      product = item["product"]
      quantity = item["quantity"]
      price = product.price * quantity

      total += price

      print(f"{product.name} x {quantity}={price}")

    print("Total::",total)