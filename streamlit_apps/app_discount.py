import streamlit as st

st.title("Price Calculator")

price = st.number_input("Enter product price", min_value=0.0, value=1000.0)
discount = st.slider("Discount percentage (%)", 0, 50, 10)

if st.button("Calculate Discount"):
    discounted_price = price - (price * discount / 100)

    st.success("Final Price: " + str(round(discounted_price, 2)))
    st.write("Original Price:", price)
    st.write("Discount:", str(discount) + "%")

    # Optional: compare price before and after discount.
    st.write("Before | After")
    st.table([
        ["Before", "After"],
        [round(price, 2), round(discounted_price, 2)]
    ])
