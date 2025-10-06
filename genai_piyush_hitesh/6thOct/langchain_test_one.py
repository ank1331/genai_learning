from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from qdrant_client import QdrantClient
from langchain_qdrant import QdrantVectorStore


pdf_path = Path(__file__).parent / "pdf_guide.pdf"


loader = PyPDFLoader(file_path = pdf_path)


docs = loader.load()


text_splitter = RecursiveCharacterTextSplitter(
    chunk_size = 1000,
    chunk_overlap = 200
)



split_docs = text_splitter.split_documents(docs)

embedder = OpenAIEmbeddings(
    model = "text-embedding-3-large",
    api_key = ""
    )


# vector_store = QdrantVectorStore.from_documents(
#     documents=[],
#     url = "http://localhost:6333",
#     collection_name= "learning_langchain",
#     embedding= embedder
# )

# vector_store.add_documents(documents=split_docs)

retriver = QdrantVectorStore.from_existing_collection(
        url = "http://localhost:6333",
        collection_name= "learning_langchain",
        embedding= embedder
)

search_result = retriver.similarity_search(
    query=" what is FS module"
)

print(search_result)


print(len(docs))
