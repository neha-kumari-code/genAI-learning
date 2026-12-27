from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import CharacterTextSplitter

splitter = CharacterTextSplitter(
    separator='',
    chunk_size=100,
    chunk_overlap=20
)

loader = PyPDFLoader('Microwave Book-394-403.pdf')

docs = loader.load()

splitted_docs = splitter.split_documents(docs)

print(splitted_docs[0].page_content)