from langchain_text_splitters import CharacterTextSplitter

text = """
Why overlap?

Imagine a sentence starts at the end of one chunk and its important explanation continues in the next chunk. Without overlap, some context can be lost when retrieving individual chunks.

Overlap helps preserve continuity.
3. RecursiveCharacterTextSplitter
This is another important splitter that you'll frequently use in RAG applications.

Unlike CharacterTextSplitter, it tries multiple separators in a hierarchy
"""

splitter = CharacterTextSplitter(
    separator='',
    chunk_size=50,
    chunk_overlap=0
)

docs = splitter.split_text(text)
print(docs)