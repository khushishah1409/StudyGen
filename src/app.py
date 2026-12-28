import streamlit as st
from summary import generate_answer

# Page configuration
st.set_page_config(
    page_title="StudyGen AI",
    page_icon="📚",
    layout="wide"
)

# Application heading
st.title("📚 StudyGen AI")
st.subheader("Your Personal AI Study Assistant")

st.write(
    "Ask questions from your uploaded study materials "
    "and get simple AI-powered explanations."
)

# Sidebar
with st.sidebar:
    st.title("StudyGen")
    st.write("AI-Powered Study Assistant")
    st.divider()
    st.info("Powered by Generative AI and RAG")

# User question
st.divider()
st.header("Ask Your Study Question")

query = st.text_input(
    "Enter your question:",
    placeholder="What is image processing?"
)

# Generate answer
if st.button("Generate Answer"):
    if query.strip():

        with st.spinner("Generating your answer..."):
            try:
                answer = generate_answer(query)
                st.subheader("StudyGen Answer")
                st.write(answer)

            except Exception as e:
                st.error(f"Error: {e}")

    else:
        st.warning("Please enter a question.")