
import json
import os
from datetime import datetime

PRODUCT_FILE = "products.json"
SALES_FILE = "sales.json"
LOG_FILE = "system.log"


# Logging function
def write_log(message):
    with open(LOG_FILE, "a") as f:
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        f.write(f"[{timestamp}] {message}\n")

#Initialize function
def initialize_files():
    if not os.path.exists(PRODUCT_FILE):
        with open(PRODUCT_FILE, "w") as f:
            json.dump([], f)

    if not os.path.exists(SALES_FILE):
        with open(SALES_FILE, "w") as f:
            json.dump([], f)

initialize_files()

#Add product function

def get_products():
    with open(PRODUCT_FILE, "r") as f:
        return json.load(f)


def save_products(products):
    with open(PRODUCT_FILE, "w") as f:
        json.dump(products, f, indent=4)


def add_product(name, price, stock):
    products = get_products()

    new_product = {
        "id": len(products) + 1,
        "name": name,
        "price": price,
        "stock": stock
    }

    products.append(new_product)
    save_products(products)

    write_log(f"Product Added: {name}")

#Update stock function

def update_stock(product_id, new_stock):
    products = get_products()

    for product in products:
        if product["id"] == product_id:
            product["stock"] = new_stock

    save_products(products)

    write_log(f"Stock Updated for Product ID {product_id}")

#Sales Functions

def get_sales():
    with open(SALES_FILE, "r") as f:
        return json.load(f)


def save_sales(sales):
    with open(SALES_FILE, "w") as f:
        json.dump(sales, f, indent=4)


def record_sale(product_name, quantity, total):
    sales = get_sales()

    new_sale = {
        "id": len(sales) + 1,
        "product_name": product_name,
        "quantity": quantity,
        "total": total,
        "sale_date": datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    }

    sales.append(new_sale)
    save_sales(sales)

    write_log(f"Sale Recorded: {product_name}")