import os
from pypdf import PdfReader

def load_documents(data_folder="data"):
    documents = []

    for filename in os.listdir(data_folder):
        filepath = os.path.join(data_folder, filename)

        if filename.endswith(".txt") or filename.endswith(".md"):
            with open(filepath, "r", encoding="utf-8") as f:
                text = f.read()

            documents.append({
                "source": filename,
                "content": text
            })

        elif filename.endswith(".pdf"):
            reader = PdfReader(filepath)

            pdf_text = ""

            for page in reader.pages:
                extracted = page.extract_text()
                if extracted:
                    pdf_text += extracted + "\n"

            documents.append({
                "source": filename,
                "content": pdf_text
            })

    return documents


if __name__ == "__main__":

    docs = load_documents()

    print()

    print("Documents Loaded:\n")

    for doc in docs:
        print(doc["source"])
        print("-" * 30)
        print(doc["content"][:150])
        print()