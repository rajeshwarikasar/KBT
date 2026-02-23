import streamlit as st

st.title("CHATBOT")

question=st.text_input("Ask me anything ")
if st.button("send"):
    st.write("You asked: ",question)
    st.write("Getting your answer........")
    