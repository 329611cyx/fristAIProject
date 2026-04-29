import streamlit as st
import requests

st.title("🤖 Multi-Agent AI Dev System")

task = st.text_input("Enter task")

if st.button("Run"):
    res = requests.post("http://127.0.0.1:8000/run", json={"task": task}).json()

    st.subheader("Plan")
    st.write(res["plan"])

    st.subheader("Code A")
    st.code(res["code_A"])

    st.subheader("Code B")
    st.code(res["code_B"])

    st.subheader("Review")
    st.write(res["review"])

    st.subheader("Execution")
    st.write(res["execution"])
