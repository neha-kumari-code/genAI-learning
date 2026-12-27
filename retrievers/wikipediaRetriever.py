from langchain_community.retrievers import WikipediaRetriever

retriever = WikipediaRetriever(
    top_k_results = 2,
    lang="en"
)

docs = retriever.invoke("virat kohli")
for doc in docs:
    print(doc.page_content)