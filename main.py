from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma

loader = PyPDFLoader("C:\\Users\\DELL\\PycharmProjects\\pythonProjectkk\\rag-document-assistant\\5a-Prompt.pdf")
documents = loader.load()

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)

chunks = text_splitter.split_documents(documents)

embeddings = HuggingFaceEmbeddings()

vectorstore = Chroma.from_documents(
    chunks,
    embeddings
)

query = "What is prompt engineering?"

docs = vectorstore.similarity_search(query)

print(docs[0].page_content)


query = "Explain prompt engineering in simple words"

docs = vectorstore.similarity_search(query)

context = docs[0].page_content

print("Context found:\n")
print(context)