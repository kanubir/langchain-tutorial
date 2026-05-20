import streamlit as st
import rng_langchain_helper as lhl

st.title("Restaurant Name Generator")

cuisine = st.sidebar.selectbox("Pick a Cuisine", ("Chinese", "French", "Greek", "Indian", "Italian", "Japanese", "Korean", "Mexican", "Thai", "Turkish"))

if cuisine:
    response = lhl.generate_restaurant_name_and_items(cuisine)
    st.header(response['restaurant_name'].strip().strip('"'))
    menu_items = response['menu_items'].strip().strip('"').split(',')
    st.write("**Menu Items**")
    for menu_item in menu_items:
        st.write("-", menu_item)