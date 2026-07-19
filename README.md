# 🚀 LangChain RAG Chatbot with Gemini & ChromaDB

A production-style Retrieval-Augmented Generation (RAG) chatbot built using **LangChain 1.x**, **Google Gemini**, and **ChromaDB**. The project demonstrates the complete RAG workflow—from document ingestion and chunking to semantic retrieval and AI-powered question answering.

---

## 📌 Features

* 📄 Load PDF documents using **PyPDFLoader**
* ✂️ Intelligent document chunking with **RecursiveCharacterTextSplitter**
* 🧠 Generate embeddings using **Google Gemini Embeddings**
* 🗄️ Store vector embeddings in **ChromaDB**
* 🔍 Perform semantic similarity search
* 🤖 Answer questions using **Gemini 2.5 Flash**
* ⚡ Built with the modern **LangChain 1.x LCEL (LangChain Expression Language)** pipeline
* 🏗️ Modular and easy-to-extend project structure

---

# 🏗️ Architecture

```
                     PDF Document
                          │
                          ▼
                 PyPDFLoader
                          │
                          ▼
      RecursiveCharacterTextSplitter
                          │
                          ▼
          GoogleGenerativeAIEmbeddings
                          │
                          ▼
                    ChromaDB
                          │
                          ▼
                     Retriever
                          │
                          ▼
                  Retrieved Documents
                          │
                          ▼
                    format_docs()
                          │
                          ▼
                ChatPromptTemplate
                          │
                          ▼
            Gemini 2.5 Flash (LLM)
                          │
                          ▼
                 StrOutputParser
                          │
                          ▼
                     Final Answer
```

---

# 📂 Project Structure

```
rag_model/
│
├── documents/
│   └── sample.pdf
│
├── chroma_db/
│
├── ingest.py          # Loads PDF and stores embeddings
├── rag.py             # RAG pipeline using LCEL
├── main.py            # Interactive chatbot
│
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

# ⚙️ Technologies Used

* Python 3.12+
* LangChain 1.x
* LangChain Chroma
* LangChain Google Generative AI
* ChromaDB
* Google Gemini 2.5 Flash
* Gemini Embedding Model
* PyPDF
* python-dotenv

---

# 📦 Installation

Clone the repository:

```bash
git clone https://github.com/your-username/rag_model.git

cd rag_model
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file:

```env
GOOGLE_API_KEY=YOUR_API_KEY
```

---

# 📄 Index Documents

Place your PDF inside the `documents/` folder.

Run:

```bash
python ingest.py
```

This will:

* Load the PDF
* Split it into chunks
* Generate embeddings
* Store them inside ChromaDB

---

# 💬 Start the Chatbot

```bash
python main.py
```

Example:

```
You : What is Machine Learning?

AI :
Machine Learning is a subset of Artificial Intelligence that enables computers to learn from data without being explicitly programmed.
```

---

# 🧠 RAG Pipeline

### Document Ingestion

```
PDF
 ↓
PyPDFLoader
 ↓
Chunking
 ↓
Embeddings
 ↓
ChromaDB
```

### Query Pipeline

```
Question
 ↓
Retriever
 ↓
Relevant Chunks
 ↓
Prompt
 ↓
Gemini
 ↓
Answer
```

---

# 📚 What I Learned

During this project I implemented and understood:

* Retrieval-Augmented Generation (RAG)
* Document Loading
* Recursive Chunking
* Embedding Generation
* Vector Databases
* Semantic Search
* ChromaDB
* LangChain LCEL
* RunnableParallel
* RunnableLambda
* RunnablePassthrough
* Prompt Engineering
* Output Parsing

---

# 🚀 Future Improvements

* Conversation Memory
* Metadata Filtering
* Multi-Query Retriever
* Parent Document Retriever
* Context Compression Retriever
* Hybrid Search (BM25 + Vector Search)
* Streaming Responses
* LangGraph Integration
* FastAPI Backend
* React Frontend
* Docker Deployment

---

# 📜 License

This project is released under the MIT License.

---

# ⭐ If you found this project helpful

Feel free to star the repository and explore the code. Feedback and contributions are always welcome.
