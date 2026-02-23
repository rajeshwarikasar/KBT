import streamlit as st

st.title("**BASIC CALCULATOR**")

num1 = st.number_input("Enter the first number:")
num2 = st.number_input("Enter the second number:")

operation=st.selectbox("Choose the operation to be performed: ",["ADD","SUB","MUL","DIV"])
if st.button("Calculate "):
    if operation=="ADD":
        st.write(int(num1+num2))
    elif operation=="SUB":
        st.write(int(num1-num2))
    elif operation=="MUL":
        st.write(int(num1*num2))
    elif operation=="DIV":
        if num2!=0:
            st.write(int(num1/num2))
        else:
            st.write("INVALID")
    else:
        st.write("INVALID CHOICE!!!!")