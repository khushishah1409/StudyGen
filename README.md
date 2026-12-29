
# 📚 StudyGen – AI-Powered Study Assistant

StudyGen is an AI-powered study assistant that helps students understand and revise their study materials using Generative AI and Retrieval-Augmented Generation (RAG).

Students can upload study material and ask questions to receive relevant answers based on the provided content.

## 🚀 Features

1. **Question Answering** – Answers questions using uploaded study materials.
2. **Explain Like I'm 10** – Explains difficult concepts in simple language.
3. **Flashcard Generator** – Creates flashcards for quick revision.
4. **MCQ Quiz Generator** – Generates multiple-choice questions with answers and explanations.
5. **Exam Paper Generator** – Creates short-answer, long-answer and application-based questions with model answers.
6. **Answer Self-Check** – Evaluates students' answers and provides scores and improvement suggestions.
7. **Source Verification** – Displays the source document and page numbers used to generate answers.

## 🛠️ Technologies Used

- Python
- Streamlit
- Generative AI
- Retrieval-Augmented Generation (RAG)
- Groq LLM
- Hugging Face Sentence Transformers
- ChromaDB
- LangChain

## 📂 Project Structure

```text
StudyGen/
│
├── data/
│   ├── chunks.json
│   └── study_material.pdf
│
├── src/
│   ├── app.py
│   ├── ingestion.py
│   ├── retrieval.py
│   └── summary.py
│
├── vector_db/
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/khushishah1409/StudyGen.git
cd StudyGen
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows PowerShell:

```bash
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure the API key

Create a `.env` file in the project root and add your Groq API key:

```text
GROQ_API_KEY=your_groq_api_key
```

Keep your API key private. Do not upload `.env` to GitHub.

### 6. Run the application

```bash
streamlit run src/app.py
```

Open the local URL displayed in the terminal, usually:

```text
http://localhost:8501
```

## 🔄 How StudyGen Works

1. Study material is processed and divided into smaller text chunks.
2. Text chunks are converted into numerical embeddings.
3. Embeddings are stored in ChromaDB.
4. When a student asks a question, relevant chunks are retrieved.
5. The retrieved context is passed to the Generative AI model.
6. The model generates an answer based on the available study material.
7. Source information helps students verify the answer.

## 🎯 Project Objective

The main objective of StudyGen is to make learning easier, faster and more interactive by allowing students to understand concepts, practise questions and evaluate their knowledge using AI.

## 👩‍💻 Developed By

**Khushi Shah**

PGDM – AI & Data Science  
Adani Institute of Digital Technology

---

*StudyGen – Learn Smarter with AI!*
