from langchain_chroma import Chroma
from langchain_core.documents import Document

documents = [
    Document(page_content="Virat Kohli is an Indian cricketer."),
    Document(page_content="Rohit Sharma is an Indian cricketer.")
]

# Use a simple local embedding function for this test
from langchain_core.embeddings import FakeEmbeddings

embedding_model = FakeEmbeddings(size=3072)

print("Creating Chroma collection...", flush=True)

vector_store = Chroma.from_documents(
    documents=documents,
    embedding=embedding_model,
    collection_name="chroma_test"
)

print("Chroma collection created!", flush=True)

results = vector_store.similarity_search(
    "Indian cricketer",
    k=2
)

print("Retrieved documents:", len(results))

for doc in results:
    print(doc.page_content)