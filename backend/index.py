from pathlib import Path
import pymupdf
import chromadb
from langchain_text_splitters import RecursiveCharacterTextSplitter

splitter = RecursiveCharacterTextSplitter(chunk_size=700, chunk_overlap=100)
client = chromadb.PersistentClient(path="vector_store")

# purana data hata kar naya banata hai
if "finbase" in [c.name for c in client.list_collections()]:
    client.delete_collection("finbase")
collection = client.create_collection("finbase", metadata={"hnsw:space": "cosine"})

for pdf in sorted(Path("data").glob("*.pdf")):
    for number, page in enumerate(pymupdf.open(pdf), start=1):
        text = " ".join(page.get_text().split())
        for i, piece in enumerate(splitter.split_text(text)):
            collection.add(
                ids=[f"{pdf.stem}-{number}-{i}"],
                documents=[piece],
                metadatas=[{"source": pdf.name, "page": number}],
            )

print("Saved chunks:", collection.count())

