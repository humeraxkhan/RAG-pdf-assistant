# 📄 AI PDF Assistant (RAG)

This project is an AI-powered document assistant that allows users to upload a PDF and ask questions about its content.

The system uses **Retrieval-Augmented Generation (RAG)** concepts to retrieve relevant information from documents using semantic search.

---

## 🚀 Features

- Upload PDF documents
- Extract text from PDFs
- Split documents into chunks
- Generate embeddings for semantic understanding
- Store embeddings in a vector database
- Retrieve relevant sections of the document
- Ask questions about document content
- Simple web interface using Streamlit

---

## 🧠 How It Works

The project follows a **RAG pipeline**:

PDF Upload  
↓  
Text Extraction  
↓  
Chunking  
↓  
Embeddings Generation  
↓  
Vector Database Storage  
↓  
Semantic Search  
↓  
Relevant Context Retrieval

This allows the system to find the most relevant parts of the document for a user's query.

---

## 🛠️ Technologies Used

- Python
- LangChain
- HuggingFace Embeddings
- ChromaDB (Vector Database)
- Streamlit

---

## 📂 Project Structure

```
rag-pdf-assistant
│
├── app.py
├── main.py
├── sample.pdf
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

Clone the repository:

```
git clone https://github.com/your-username/rag-pdf-assistant.git
```

Navigate to the project folder:

```
cd rag-pdf-assistant
```

Create a virtual environment:

```
python -m venv venv
```

Activate the virtual environment:

Windows:

```
venv\Scripts\activate
```

Install dependencies:

```
pip install -r requirements.txt
```

---

## ▶️ Running the Application

Start the Streamlit app:

```
streamlit run app.py
```

The application will open in your browser.

---

## 💡 Example Questions

You can ask questions like:

```
What is prompt engineering?
Summarize the document.
Explain the main idea of this lecture.
```

The system retrieves the most relevant information from the uploaded PDF.

---

## 📈 Future Improvements

- Chat history / conversation memory
- Support for multiple PDFs
- LLM generated answers
- Source citations in responses
- Improved UI

---

## 👩‍💻 Author

Humera Khan  
MSc Advanced Artificial Intelligence
