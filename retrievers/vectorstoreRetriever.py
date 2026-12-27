from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_chroma import Chroma
load_dotenv()
print("Environment loaded")
embedding_model = GoogleGenerativeAIEmbeddings(
    model="models/gemini-embedding-001"
)
print("Embedding model initialized")
print("Script started")


from langchain_core.documents import Document

doc1 = Document(
    page_content="Virat Kohli is an Indian cricketer known for his aggressive batting style. He has played for Royal Challengers Bengaluru in the IPL.",
    metadata={"player": "Virat Kohli", "team": "RCB"}
)

doc2 = Document(
    page_content="Rohit Sharma is an Indian cricketer known for his excellent batting and leadership. He has captained Mumbai Indians in the IPL.",
    metadata={"player": "Rohit Sharma", "team": "MI"}
)

doc3 = Document(
    page_content="MS Dhoni is a former Indian international cricketer known for his calm captaincy, wicketkeeping, and finishing abilities. He has played for Chennai Super Kings.",
    metadata={"player": "MS Dhoni", "team": "CSK"}
)

doc4 = Document(
    page_content="Jasprit Bumrah is an Indian fast bowler famous for his yorkers and unusual bowling action. He represents Mumbai Indians in the IPL.",
    metadata={"player": "Jasprit Bumrah", "team": "MI"}
)

doc5 = Document(
    page_content="Hardik Pandya is an Indian all-rounder who contributes with both batting and fast bowling. He has captained Mumbai Indians.",
    metadata={"player": "Hardik Pandya", "team": "MI"}
)

doc6 = Document(
    page_content="Ravindra Jadeja is an Indian all-rounder known for his left-handed batting, spin bowling, and excellent fielding. He has represented Chennai Super Kings.",
    metadata={"player": "Ravindra Jadeja", "team": "CSK"}
)

documents = [doc1, doc2, doc3, doc4, doc5, doc6]
print("Documents created:", len(documents))
print("Starting embedding generation and Chroma insertion...")

vector_store = Chroma.from_documents(
    documents = documents,
    embedding= embedding_model,
    collection_name="my_collections"
)
print("Vector store created")
retriever = vector_store.as_retriever(search_kwargs={"k":2})
print("Retriever created")
query = "Who can contribute in multiple departments of cricket?"
print("Query:", query)
results = retriever.invoke(query)
print("Results received:", len(results))
for doc in results:
    print(doc.page_content)