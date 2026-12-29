
import streamlit as st
from summary import generate_answer, generate_answer_with_sources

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

# Question Answering with Source Verification
st.divider()
st.header("Ask Your Study Question")

query = st.text_input(
    "Enter your question:",
    placeholder="What is image processing?"
)

if st.button("Generate Answer"):
    if query.strip():
        with st.spinner("Generating your answer..."):
            try:
                result = generate_answer_with_sources(query)

                st.subheader("StudyGen Answer")
                st.markdown(result["answer"])

                # Display retrieved source information
                st.subheader("📚 Source Verification")

                if result["sources"]:
                    for i, source in enumerate(result["sources"], start=1):
                        st.write(f"**Source {i}:** {source['source']}")
                        st.write(f"**Page:** {source['page']}")
                else:
                    st.warning("No source information available.")

            except Exception as e:
                st.error(f"Error: {e}")
    else:
        st.warning("Please enter a question.")

# Explain Like I'm 10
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
                    "like explaining it to a 10-year-old: "
                    + eli10_query
                )

                st.subheader("Simple Explanation")
                st.write(eli10_answer)

            except Exception as e:
                st.error(f"Error: {e}")
    else:
        st.warning("Please enter a topic.")

# Flashcard Generator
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
                    "Create 5 study flashcards about "
                    + flashcard_topic +
                    " using the study material. "
                    "Format each as Question: and Answer:. "
                    "Keep answers short. Use plain text."
                )

                st.subheader("Your Flashcards")
                st.markdown(flashcards)

            except Exception as e:
                st.error(f"Error: {e}")
    else:
        st.warning("Please enter a topic.")

# MCQ Quiz Generator
st.divider()
st.header("📝 MCQ Quiz Generator")

quiz_topic = st.text_input(
    "Enter a topic for MCQs:",
    placeholder="Image Processing",
    key="quiz_topic"
)

if st.button("Generate MCQ Quiz"):
    if quiz_topic.strip():
        with st.spinner("Generating MCQs..."):
            try:
                quiz = generate_answer(
                    "Create 5 multiple-choice questions about "
                    + quiz_topic +
                    " using only the study material. "
                    "For each question, provide four options "
                    "(A, B, C, D), the correct answer, and a "
                    "short explanation. "
                    "Use clear plain-text formatting. "
                    "Do not use HTML tags or <br>. "
                    "Put each option on a separate line."
                )

                st.subheader("Your MCQ Quiz")
                st.markdown(quiz)

            except Exception as e:
                st.error(f"Error: {e}")
    else:
        st.warning("Please enter a topic.")

# Exam Paper Generator
st.divider()
st.header("📄 Exam Paper Generator")

exam_topic = st.text_input(
    "Enter a topic for the exam paper:",
    placeholder="Image Processing",
    key="exam_topic"
)

if st.button("Generate Exam Paper"):
    if exam_topic.strip():
        with st.spinner("Preparing your exam paper..."):
            try:
                exam_paper = generate_answer(
                    "Create an exam paper about " + exam_topic +
                    " using only the study material. Include "
                    "5 short-answer questions, 3 long-answer questions, "
                    "and 2 application-based questions. "
                    "Provide model answers after all questions."
                )

                st.subheader("Your Exam Paper")
                st.markdown(exam_paper)

            except Exception as e:
                st.error(f"Error: {e}")
    else:
        st.warning("Please enter a topic.")

# Answer Self-Check
st.divider()
st.header("📝 Answer Self-Check")

check_question = st.text_input(
    "Enter the question:",
    key="check_question"
)

student_answer = st.text_area(
    "Write your answer:",
    key="student_answer"
)

if st.button("Evaluate My Answer"):
    if check_question.strip() and student_answer.strip():
        with st.spinner("Checking your answer..."):
            try:
                evaluation = generate_answer(
                    f"""
                    Evaluate the student's answer using the study material.

                    Question: {check_question}

                    Student's Answer: {student_answer}

                    Provide:
                    1. Score out of 10
                    2. What is correct
                    3. What is missing
                    4. Suggestions for improvement
                    5. An improved answer
                    """
                )

                st.subheader("Answer Evaluation")
                st.markdown(evaluation)

            except Exception as e:
                st.error(f"Error: {e}")
    else:
        st.warning("Please enter both the question and your answer.")
