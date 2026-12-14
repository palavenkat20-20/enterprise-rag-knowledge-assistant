
import chromadb

client = chromadb.PersistentClient(
    path="./chroma_db"
)
collection = client.get_or_create_collection(
    name="practice_vectors",
    embedding_function=None
)
collection.upsert(
    ids=["doc1", "doc2", "doc3"],
    documents=[
        "Employees receive 20 annual leave days.",
        "Employees receive 10 sick leave days.",
        "Office working hours are 9 AM to 6 PM."
    ],
    embeddings=[
        [0.1, 0.8, 0.2],
        [0.2, 0.7, 0.3],
        [0.9, 0.1, 0.2]
    ]
)
results = collection.query(
    query_embeddings=[[0.1, 0.8, 0.2]],
    n_results=1
)
print(results["documents"][0])



"""
import chromadb

client = chromadb.PersistentClient(
    path="./chroma_db"
)
collection = client.get_or_create_collection(
    name="employee_knowledge"
)
print("ChromaDB is ready!")
print("Stored records:", collection.count())

"""