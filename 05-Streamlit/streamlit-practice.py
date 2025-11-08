import streamlit as st  # from streamlit import header, write 열라 만힝 해야 되서 그냥 import streamlit 함
import time

st.write("hello World!!")

st.button("시작하기")

st.text_input("이름을 입력하세요", max_chars=10)

st.feedback("stars")

tab1, tab2, tab3 = st.tabs(["Agent", "Chat", "Output"])

with tab1:
    st.write("Agent")

with tab2:
    st.write("Chat")

with tab3:
    st.write("Output")


with st.chat_message("ai"):
    st.write("Hello, how are you?")

with st.chat_message("assistant"):
    st.write("I'm fine, thank you!")

with st.chat_message("human"):
    st.write("What is your name?")

with st.chat_message("user"):
    st.write("My name is Assistant.")
    with st.status("에이전트가 도구를 사용해서 답변을 생성하고 있습니다.") as status:
        time.sleep(2)
        status.update(label="에이전트가 웹도구를 사용하여 검색을 시작 합니다.")
        time.sleep(2)
        status.update(label="에이전트가 검색 결과를 확인하고 있습니다.")
        time.sleep(3)
        status.update(label="에이전트가 최종 답변을 생성하고 있습니다.")

st.chat_input("당신의 의견을 입력하세요", accept_file=True)