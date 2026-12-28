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

        # ELI10 Feature
st.divider()
st.header("🧒 Explain Like I'm 10")

eli10_query = st.text_input(
    "Enter a topic to understand simply:",
    placeholder="Explain machine learning"
)

if st.button("Explain Simply"):
    if eli10_query.strip():

        with st.spinner("Preparing a simple explanation..."):
            try:
                eli10_answer = generate_answer(
                    "Explain this topic in very simple language, "
                    "like explaining it to a 10-year-old: " + eli10_query
                )

                st.subheader("Simple Explanation")
                st.write(eli10_answer)

            except Exception as e:
                st.error(f"Error: {e}")

    else:
        st.warning("Please enter a topic.")

        # Flashcard Generation
st.divider()
st.header("🃏 Flashcard Generator")

flashcard_topic = st.text_input(
    "Enter a topic for flashcards:",
    placeholder="Image Processing"
)

if st.button("Generate Flashcards"):
    if flashcard_topic.strip():

        with st.spinner("Creating flashcards..."):
            try:
                flashcards = generate_answer(
                    "Create 5 study flashcards about " + flashcard_topic +
                    " using the study material. Format each as "
                    "Question: and Answer:. Keep answers short."
                )

                st.subheader("Your Flashcards")
                st.write(flashcards)

            except Exception as e:
                st.error(f"Error: {e}")

    else:
        st.warning("Please enter a topic.")