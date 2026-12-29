
import json
from pathlib import Path
import chromadb
from sentence_transformers import SentenceTransformer

# Locate the project folders
project_folder = Path(__file__).resolve().parent.parent
data_folder = project_folder / "data"

# Load saved chunks
chunks_file = data_folder / "chunks.json"

with open(chunks_file, "r", encoding="utf-8") as file:
    chunks = json.load(file)

# Load the embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Create ChromaDB client
client = chromadb.PersistentClient(
    path=str(project_folder / "vector_db")
)

# Access the study material collection
collection = client.get_or_create_collection(
    name="study_material"
)

# Prepare documents, IDs and source metadata
documents = [chunk["content"] for chunk in chunks]
ids = [f"chunk_{i}" for i in range(len(chunks))]
metadatas = [chunk["metadata"] for chunk in chunks]

# Generate embeddings for all documents
embeddings = model.encode(documents).tolist()

# Store documents along with their source details
collection.upsert(
    documents=documents,
    embeddings=embeddings,
    metadatas=metadatas,
    ids=ids
)

print("Documents and source details stored successfully!")
print("Total documents:", collection.count())

# Search for relevant study material
query = "What is image segmentation?"

# Generate query embedding
query_embedding = model.encode(query).tolist()

# Retrieve the top 3 matching chunks
results = collection.query(
    query_embeddings=[query_embedding],
    n_results=3,
    include=["documents", "metadatas", "distances"]
)

# Display retrieved content and its source
print("\nSearch Query:", query)

for i, document in enumerate(results["documents"][0], start=1):

    # Get source information for the retrieved chunk
    metadata = results["metadatas"][0][i - 1]
    distance = results["distances"][0][i - 1]

    print(f"\n--- Result {i} ---")
    print("Content:", document)
    print("Source:", metadata.get("source", "Not available"))
    print("Page:", metadata.get("page", "Not available"))
    print("Distance:", round(distance, 4))
