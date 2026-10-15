import streamlit as st

st.title("Product Form")
st.write("Enter product details in the sidebar.")

product_name = st.sidebar.text_input("Product Name")
category = st.sidebar.selectbox(
    "Category", ["Electronics", "Clothing", "Books", "Grocery"]
)
price = st.sidebar.number_input("Price", min_value=0.0, value=0.0)

if st.sidebar.button("Add Product"):
    if product_name.strip():
        st.success("Product added successfully!")
        st.write("Product Name:", product_name)
        st.write("Category:", category)
        st.write("Price:", price)
    else:
        st.error("Please enter a product name.")
