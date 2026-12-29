
from pathlib import Path
from dotenv import load_dotenv
import chromadb
from sentence_transformers import SentenceTransformer
from langchain_groq import ChatGroq

# Locate the project folder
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


# Retrieve relevant study material and source details
def retrieve_sources(query):

    # Generate question embedding
    query_embedding = model.encode(query).tolist()

    # Retrieve relevant chunks
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=3,
        include=["documents", "metadatas", "distances"]
    )

    # Prepare retrieved content
    context = "\n\n".join(results["documents"][0])

    # Collect source information
    sources = []

    for metadata in results["metadatas"][0]:

        source_info = {
            "source": metadata.get("source", "Not available"),
            "page": metadata.get("page", "Not available")
        }

        if source_info not in sources:
            sources.append(source_info)

    return context, sources


# Generate answer with source verification
def generate_answer_with_sources(query):

    # Retrieve study material and source details
    context, sources = retrieve_sources(query)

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

    return {
        "answer": response.content,
        "sources": sources
    }


# Existing function used by other StudyGen features
def generate_answer(query):

    result = generate_answer_with_sources(query)

    return result["answer"]


# Run directly from terminal if required
if __name__ == "__main__":

    query = input("Enter your question: ")

    result = generate_answer_with_sources(query)

    print("\nStudyGen Answer:")
    print(result["answer"])

    print("\nVerified Sources:")

    for source in result["sources"]:
        print("Source:", source["source"])
        print("Page:", source["page"])
