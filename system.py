class Product:
    def __init__(self, product_id, name, price, quantity):
        self.product_id = product_id
        self.name = name
        self.price = price
        self.quantity = quantity
        

# Create one product object
phone = Product("P001", "Samsung Phone", 500000, 10)

# Display the product details
print("Product ID:",phone.product_id)
print("Product Name:",phone.name)
print("Price:",phone.price)
print("Quantity:",phone.quantity)
#

# Create product category subclasses with different discount rates
class Electronics(Product):
    def get_discount(self):
        return 0.10

class Clothing(Product):
    def get_discount(self):
        return 0.15

class Groceries(Product):
    def get_discount(self):
        return 0.05

phone = Electronics("P001", "Samsung Phone", 500000, 10)
shirt = Clothing("P002", "T-Shirt", 25000, 20)
rice = Groceries("P003", "Rice", 3000, 50)

print(phone.name, phone.price, phone.quantity)
print("Electronics discount:", phone.get_discount() * 100, "%")

print(shirt.name, shirt.price, shirt.quantity)
print("Clothing discount:", shirt.get_discount() * 100, "%")

print(rice.name, rice.price, rice.quantity)
print("Groceries discount:", rice.get_discount() * 100, "%")

# Calculate the price after applying the category discount
def apply_discount(product):
    discount_amount = product.price * product.get_discount()
    final_price = product.price - discount_amount
    return discount_amount, final_price

for item in [phone, shirt, rice]:
    discount_amount, final_price = apply_discount(item)
    print("Product:", item.name)
    print("Discount Amount:", round(discount_amount))
    print("Price After Discount:", round(final_price))
