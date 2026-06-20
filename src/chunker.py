from langchain_text_splitters import RecursiveCharacterTextSplitter

def chunk_documents(documents):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=400,
        chunk_overlap=40
    )

    chunks = []

    for doc in documents:

        parts = splitter.split_text(doc["content"])

        for i, part in enumerate(parts):

            chunks.append({
                "text": part,
                "source": doc["source"],
                "chunk_id": i
            })

    return chunks


if __name__ == "__main__":

    from rag_pipeline import load_documents

    docs = load_documents()

    chunks = chunk_documents(docs)

    print()

    print("Chunks Created:")

    print(len(chunks))

    print()

    print(chunks[0])