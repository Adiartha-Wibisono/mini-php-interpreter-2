import streamlit as st
from php_parser import run

st.set_page_config(page_title="Mini PHP Interpreter", layout="centered")
st.title("Mini PHP-like Interpreter (PLY)")
st.caption("Simple Conditional IF with Block")

code = st.text_area("Input PHP-like Code", height=260)

if st.button("Run"):
    try:
        result = run(code)
        if result:
            st.success("\n".join(result))
        else:
            st.info("Program tidak menghasilkan output.")
    except Exception as e:
        st.error(str(e))
