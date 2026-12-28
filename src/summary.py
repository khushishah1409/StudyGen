import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

# Load environment variables
load_dotenv()

# Initialize Groq LLM
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.2
)

# Test the LLM
response = llm.invoke("Explain image processing in simple words.")

print("\nStudyGen Response:")
print(response.content)