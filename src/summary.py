from pathlib import Path
from dotenv import load_dotenv
import chromadb
from sentence_transformers import SentenceTransformer
from langchain_groq import ChatGroq

# Locate project folder
project_folder = Path(__file__).resolve().parent.parent

# Load environment variables
load_dotenv(project_folder / ".env")

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Connect to ChromaDB
client = chromadb.PersistentClient(
    path=str(project_folder / "vector_db")
)

# Access existing collection
collection = client.get_or_create_collection(
    name="study_material"
)

# Initialize Groq LLM
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.2
)

# Function to generate an answer
def generate_answer(query):

    # Generate question embedding
    query_embedding = model.encode(query).tolist()

    # Retrieve relevant study material
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=3
    )

    # Combine retrieved content
    context = "\n\n".join(results["documents"][0])

    # Create prompt
    prompt = f"""
    Answer the question using only the following study material.

    Study Material:
    {context}

    Question:
    {query}

    Provide a clear and simple explanation.
    """

    # Generate answer using Groq
    response = llm.invoke(prompt)

    return response.content


# Run directly from terminal if required
if __name__ == "__main__":
    query = input("Enter your question: ")
    print("\nStudyGen Answer:")
    print(generate_answer(query))