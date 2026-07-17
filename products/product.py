class Product:
    def __init__(self, product_id, name, category, price, stock):
        self.product_id = product_id
        self.name = name
        self.category = category
        self.price = float(price)
        self.stock = int(stock)

    def display(self):
        print("-" * 60)
        print(f"Product ID : {self.product_id}")
        print(f"Name       : {self.name}")
        print(f"Category   : {self.category}")
        print(f"Price      : ₹{self.price:.2f}")
        print(f"Stock      : {self.stock}")

    def to_dict(self):
        return {
            "ProductID": self.product_id,
            "ProductName": self.name,
            "Category": self.category,
            "Price": self.price,
            "Stock": self.stock
        }