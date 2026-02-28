import streamlit as st

st.write("""
# My Nice and Optimal Website
This Webpage is really Nice and Easy to follow
""")

st.write("""
# yo it's slidy time     
""")

x = st.slider("Just Slide like You mean It",100,200)
st.write("you slid this far",x)

st.write("""
# upload that stuff 🥴
""")

stuff = st.file_uploader("Stuff selector")