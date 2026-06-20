import os
from dotenv import load_dotenv
from google import genai
import chromadb

load_dotenv()

# Gemini Client
client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

# ChromaDB Client
chroma_client = chromadb.PersistentClient(path="./chroma_db")

collection = chroma_client.get_or_create_collection(
    name="support_kb"
)


# Generate Embedding
def get_embedding(text):

    response = client.models.embed_content(
        model="gemini-embedding-001",
        contents=text
    )

    return response.embeddings[0].values


# Store Chunks
def store_chunks(chunks):

    # Clear previous data
    try:
        existing = collection.get()

        if existing["ids"]:
            collection.delete(ids=existing["ids"])

    except:
        pass

    for i, chunk in enumerate(chunks):

        embedding = get_embedding(chunk["text"])

        collection.add(
            ids=[str(i)],
            embeddings=[embedding],
            documents=[chunk["text"]],
            metadatas=[
                {
                    "source": chunk["source"]
                }
            ]
        )

    print("\nEmbeddings Stored Successfully!\n")


# Retrieve Chunks
def retrieve_chunks(query, top_k=3):

    query_embedding = get_embedding(query)

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k
    )

    retrieved = []

    if results["documents"]:

        for i in range(len(results["documents"][0])):

            retrieved.append(
                {
                    "text": results["documents"][0][i],
                    "source": results["metadatas"][0][i]["source"]
                }
            )

    return retrieved


# Main Program
if __name__ == "__main__":

    from rag_pipeline import load_documents
    from chunker import chunk_documents

    print("\nLoading Documents...\n")

    docs = load_documents()

    print("Chunking Documents...\n")

    chunks = chunk_documents(docs)

    print("Creating Embeddings...\n")

    store_chunks(chunks)

    query = input("Ask a question: ")

    results = retrieve_chunks(query)

    print("\nRetrieved Documents:\n")

    for r in results:

        print("SOURCE:", r["source"])
        print()
        print(r["text"])
        print()
        print("-" * 60)