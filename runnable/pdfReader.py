from langchain.document_loaders import TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.vectorstores import FAISS
from langchain.llms import OpenAI
from langchain_openai import OpenAIEmbeddings

# load the document
loader = TextLoader("docs.txt")
documents = loader.load()

#split the document into chunks
text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
docs = text_splitter.split_documents(documents)

#convert text into embeddings and store in FAISS vector store
vector_store = FAISS.from_documents(docs, OpenAIEmbeddings())

# create a retriever from the vector store
retriever = vector_store.as_retriever()

#manually retrieve relevant documents based on a query
query = "What is the main topic of the document?"
retrieved_docs = retriever.get_relevant_documents(query)

retrieved_text = "\n".join([doc.page_content for doc in retrieved_docs])

llm = OpenAI(model_name="gpt-3.5-turbo", temperature=0)

#manually pass retrieved text to llm 
prompt = f"based on the following text, answer the question: {query}\n\n{retrieved_text}"
answer = llm.predict(prompt)

print("Answer:", answer)