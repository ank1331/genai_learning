from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from openai import OpenAI
from langchain_openai import OpenAIEmbeddings


client = OpenAI()




path = "pdf_guide.pdf"

loader = PyPDFLoader(path)
docs = loader.load()
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size = 100,
    chunk_overlap = 20
)

split_docs = text_splitter.split_documents(docs)

embedder = OpenAIEmbeddings(
    model = "text-embedding-3-large",
    api_key = ""
)


embedder.embed_documents(split_docs)





print(loader.load()[0])


