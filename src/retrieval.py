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

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Create ChromaDB client
client = chromadb.PersistentClient(
    path=str(project_folder / "vector_db")
)

# Create collection
collection = client.get_or_create_collection(
    name="study_material"
)

# Prepare chunk data
documents = [chunk["content"] for chunk in chunks]
ids = [f"chunk_{i}" for i in range(len(chunks))]

# Generate embeddings
embeddings = model.encode(documents).tolist()

# Store documents in ChromaDB
if collection.count() == 0:
    collection.add(
        documents=documents,
        embeddings=embeddings,
        ids=ids
    )

print("Documents stored successfully!")
print("Total documents:", collection.count())

# Search for relevant content
query = "What is image segmentation?"

# Generate query embedding
query_embedding = model.encode(query).tolist()

# Retrieve top 3 matching chunks
results = collection.query(
    query_embeddings=[query_embedding],
    n_results=3
)

# Display retrieved results
print("\nSearch Query:", query)

for i, document in enumerate(results["documents"][0], start=1):
    print(f"\n--- Result {i} ---")
    print(document)

    # Display retrieved results with similarity distance
for i, document in enumerate(results["documents"][0], start=1):
    distance = results["distances"][0][i - 1]

    print(f"\n--- Result {i} ---")
    print("Distance:", round(distance, 4))
    print("Content:", document)