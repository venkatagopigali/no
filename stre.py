import streamlit as st
st.title("hello world")
text_box1=st.number_input("Enter a text")
text_box2=st.number_input("enter a text")
button=st.button("click")
if button:
    c=text_box1+text_box2
    st.write(c)
a=st.selectbox(label="hello",options=["one","two","three"])
but1=st.button("no")
if but1:
    if a=="one":
        st.write("good")
    elif a=="two":
        st.write("medium")
    else:
        st.write("bad")
cb=st.checkbox("one")