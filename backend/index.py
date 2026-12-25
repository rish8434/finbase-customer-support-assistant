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

question = input("Sawaal likho: ")
result = collection.query(query_texts=[question], n_results=4)
for text, meta, distance in zip(result["documents"][0], result["metadatas"][0], result["distances"][0]):
    print(meta["source"], "page", meta["page"], "distance", round(distance, 2))
    print(text[:200], "\n")