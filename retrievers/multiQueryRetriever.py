from langchain_community.vectorstores import FAISS
from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain.retrievers.multi_query import MultiQueryRetriever
load_dotenv()

embedding_model = GoogleGenerativeAIEmbeddings(
    model="models/gemini-embedding-001"
)

docs = [""]
vector_store = FAISS.from_documents(
    documents=docs,
    embedding=embedding_model
)

retriever = MultiQueryRetriever.from_llm(
    retriever = vector_store.as_retriever(search_kwargs={"k":3}),
    llm=ChatOpenAI(model="gpt-3.5-turbo")
)
 
query=""

results = retriever.invoke(query)