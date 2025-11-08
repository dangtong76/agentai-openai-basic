import streamlit as st

st.header("모두 좋은하루 되세요")

message = st.text_input("당신의 이름을 입력하세요")

st.write(f"안녕하세요, {message}님!")

