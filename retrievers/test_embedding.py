from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings

load_dotenv()

embedding_model = GoogleGenerativeAIEmbeddings(
    model="models/gemini-embedding-001"
)

print("Generating embedding...", flush=True)

result = embedding_model.embed_documents([
    "Virat Kohli is an Indian cricketer.",
    "Rohit Sharma is an Indian cricketer."
])

print("Embeddings generated successfully!")
print("Number of embeddings:", len(result))
print("Vector dimensions:", len(result[0]))