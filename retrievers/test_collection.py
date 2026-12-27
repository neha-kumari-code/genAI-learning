import chromadb

print("Creating Chroma client...", flush=True)

client = chromadb.Client()

print("Creating collection...", flush=True)

collection = client.create_collection(
    name="test_collection"
)

print("Collection created!", flush=True)

collection.add(
    ids=["1", "2"],
    documents=[
        "Virat Kohli is an Indian cricketer.",
        "Rohit Sharma is an Indian cricketer."
    ],
    embeddings=[
        [0.1] * 3072,
        [0.2] * 3072
    ]
)

print("Documents inserted successfully!", flush=True)

results = collection.query(
    query_embeddings=[[0.15] * 3072],
    n_results=2
)

print("Query successful!", flush=True)
print(results["documents"])