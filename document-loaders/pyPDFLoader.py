from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader('Microwave Book-472-492.pdf')
docs = loader.load()
print(len(docs))
print(docs[0].page_content)
print(docs[0].metadata)
