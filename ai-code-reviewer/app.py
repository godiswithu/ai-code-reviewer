import streamlit as st
from analyzer import analyze_code
from feedback import generate_feedback

st.set_page_config(page_title="AI Code Reviewer", layout="centered")

st.title("🤖 AI Code Reviewer for Beginners")
st.write("Upload a Python (.py) file to get instant feedback on your code.")

uploaded_file = st.file_uploader("Choose a Python file", type=["py"])

if uploaded_file is not None:
    code = uploaded_file.read().decode("utf-8")

    st.subheader("📄 Uploaded Code")
    st.code(code, language="python")

    if st.button("Analyze Code"):
        results = analyze_code(code)
        feedback = generate_feedback(results)

        st.subheader("🧠 Review Feedback")
        for msg in feedback:
            st.write(msg)
