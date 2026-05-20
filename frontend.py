import streamlit as st
import pandas as pd
from datetime import datetime

from backend import (
    add_product,
    get_products,
    update_stock,
    record_sale,
    get_sales
)

# Create Main Function
def run_app():

    # Configure Streamlit Page
    st.set_page_config(
        page_title="Billing System",
        layout="wide"
    )

    st.title("Billing and Sales Management System")

    # Sidebar Menu
    menu = [
        "Dashboard",
        "Add Product",
        "Billing",
        "Sales Report"
    ]

    choice = st.sidebar.selectbox("Menu", menu)

    # Dashboard page
    if choice == "Dashboard":

        products = get_products()
        sales = get_sales()

        total_products = len(products)

        total_sales = (
            sum([sale["total"] for sale in sales])
            if sales else 0
        )

        st.metric("Products", total_products)
        st.metric("Revenue", total_sales)

        df = pd.DataFrame(products)
        st.dataframe(df)

    # Add product page
    elif choice == "Add Product":

        name = st.text_input("Product Name")
        price = st.number_input("Price", min_value=0.0)
        stock = st.number_input("Stock", min_value=0)

        if st.button("Add Product"):

            add_product(name, price, stock)
            st.success("Product Added")

    # Billing page
    elif choice == "Billing":

        products = get_products()

        if not products:
            st.warning("No products available")
            return

        product_dict = {
            product["name"]: product
            for product in products
        }

        selected_product = st.selectbox(
            "Select Product",
            list(product_dict.keys())
        )

        # Billing calculation
        quantity = st.number_input(
            "Quantity",
            min_value=1,
            step=1
        )

        price = product_dict[selected_product]["price"]

        total = quantity * price

        st.write(f"Total = ₹ {total}")

        # Generate Bill
        if st.button("Generate Bill"):

            stock = product_dict[selected_product]["stock"]

            if quantity > stock:
                st.error("Insufficient stock")

            else:
                new_stock = stock - quantity

                update_stock(
                    product_dict[selected_product]["id"],
                    new_stock
                )

                record_sale(
                    selected_product,
                    quantity,
                    total
                )

                st.success("Bill Generated")

    # Sales Report
    elif choice == "Sales Report":

        sales = get_sales()

        if not sales:
            st.warning("No sales data available")
            return

        df = pd.DataFrame(sales)

        st.dataframe(df)

        st.bar_chart(
            df.groupby("product_name")["quantity"].sum()
        )

if __name__ == "__main__":
    run_app()
