import csv
from config import PRODUCT_FILE
from products.product import Product


class ProductManager:

    def load_products(self):
        products = []

        try:
            with open(PRODUCT_FILE, "r", newline="") as file:
                reader = csv.DictReader(file)

                for row in reader:
                    product = Product(
                        row["ProductID"],
                        row["ProductName"],
                        row["Category"],
                        row["Price"],
                        row["Stock"]
                    )

                    products.append(product)

        except FileNotFoundError:
            pass

        return products

    def save_products(self, products):

        with open(PRODUCT_FILE, "w", newline="") as file:

            fieldnames = [
                "ProductID",
                "ProductName",
                "Category",
                "Price",
                "Stock"
            ]

            writer = csv.DictWriter(file, fieldnames=fieldnames)

            writer.writeheader()

            for product in products:
                writer.writerow(product.to_dict())

    def add_product(self):

        products = self.load_products()

        product_id = input("Enter Product ID : ")

        for p in products:
            if p.product_id == product_id:
                print("Product ID already exists.")
                return

        name = input("Enter Product Name : ")
        category = input("Enter Category : ")
        price = float(input("Enter Price : "))
        stock = int(input("Enter Stock : "))

        new_product = Product(
            product_id,
            name,
            category,
            price,
            stock
        )

        products.append(new_product)

        self.save_products(products)

        print("Product Added Successfully.")

    def view_products(self):

        products = self.load_products()

        if len(products) == 0:
            print("No Products Found")
            return

        for product in products:
            product.display()

    def search_product(self):

        pid = input("Enter Product ID : ")

        products = self.load_products()

        for product in products:
            if product.product_id == pid:
                product.display()
                return

        print("Product Not Found")

    def update_product(self):

        pid = input("Enter Product ID : ")

        products = self.load_products()

        for product in products:

            if product.product_id == pid:

                product.name = input("New Name : ")
                product.category = input("New Category : ")
                product.price = float(input("New Price : "))
                product.stock = int(input("New Stock : "))

                self.save_products(products)

                print("Updated Successfully")

                return

        print("Product Not Found")

    def delete_product(self):

        pid = input("Enter Product ID : ")

        products = self.load_products()

        for product in products:

            if product.product_id == pid:

                products.remove(product)

                self.save_products(products)

                print("Deleted Successfully")

                return

        print("Product Not Found")