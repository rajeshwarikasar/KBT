import streamlit as st

st.title("Welcome to basic streamlit app")

age=st.slider("Select your age ",1,100)
city=st.selectbox("Select your city ",["Delhi","Mumbai","Pune","Nashik"])

if st.button("Show details:"):
    st.write("AGE",age)
    st.write("City",city)