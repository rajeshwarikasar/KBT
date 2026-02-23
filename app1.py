import streamlit as st

st.title("Input App")
name=st.text_input("Enter ypur name: ")
if st.button("submit"):
    st.write("Hello" ,name)