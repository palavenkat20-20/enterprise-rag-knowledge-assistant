
import chromadb

# Create persistent database
client = chromadb.PersistentClient(path="./chroma_db")

# Create or open collection
collection = client.get_or_create_collection(
    name="enterprise_documents",
    embedding_function=None
)

def store_chunks(chunks, embeddings, file_id, filename):
    ids = []
    documents = []
    metadatas = []
    
    for index, chunk in enumerate(chunks):
        ids.append(f"{file_id}_{index}")
        documents.append(chunk["text"])
        metadatas.append({
            "page": chunk["page"],
            "filename": filename,
            "file_id": file_id
        })
        
    collection.upsert(
        ids=ids,
        documents=documents,
        embeddings=embeddings,
        metadatas=metadatas
    )

def search_documents(question_embedding, file_id, top_k=3):
    results = collection.query(
        query_embeddings=[question_embedding],
        n_results=top_k,
        where={"file_id": file_id}
    )
    
    matches = []
    for text, metadata, distance in zip(
        results["documents"][0],
        results["metadatas"][0],
        results["distances"][0]
    ):
        matches.append({
            "text": text,
            "page": metadata["page"],
            "filename": metadata["filename"],
            "distance": distance
        })
        
    return matches

def document_exists(file_id):
    results = collection.get(
        where={"file_id": file_id},
        limit=1
    )
    return len(results["ids"]) > 0

#--- added the below as per the 7th document,6th step 

def filter_relevant_chunks(chunks, max_distance):
    relevant = []
    for chunk in chunks:
        if chunk["distance"] <= max_distance:
            relevant.append(chunk)
    return relevant

