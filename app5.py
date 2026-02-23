

import streamlit as st


st.markdown("""
<style>
            .stButton > button
            {
            background-color:yellow;
            color:blue;
            border-radius:50%;
            }
            .stSelectBox > selectbox
            {
            background-color:green;

            }
</style>

""",unsafe_allow_html=True)





st.title("Welcome to basic streamlit app")
fname=st.text_input("Enter your first name: ")
lname=st.text_input("Enter your last name: ")
dob=st.date_input("Enter your DOB")
age=st.slider("Select your age ",1,100)
city=st.selectbox("Select your city ",["Delhi","Mumbai","Pune","Nashik"])
gender=st.radio("Select Gender",["Male","Female"])

if st.button("Show details:"):
    st.write("NAME : ",fname+lname)
    st.write("AGE : ",age)
    st.write("City : ",city)
    st.write("Gender : ",gender)
    st.write("Date of Birth : ",dob)