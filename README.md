# 🤖 Simple RAG System

> A Retrieval Augmented Generation (RAG) system built from scratch using Python. Chat with your documents using AI - 100% free and runs locally!

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Ollama](https://img.shields.io/badge/LLM-Ollama-black.svg)](https://ollama.ai)

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Demo](#demo)
- [Architecture](#architecture)
- [Installation](#installation)
- [Usage](#usage)
- [How It Works](#how-it-works)
- [Project Structure](#project-structure)
- [Configuration](#configuration)
- [Troubleshooting](#troubleshooting)
- [Future Roadmap](#future-roadmap)
- [Contributing](#contributing)
- [What I Learned](#what-i-learned)
- [License](#license)

## 🎯 Overview

This project demonstrates a complete RAG (Retrieval Augmented Generation) system implementation from scratch. Unlike traditional chatbots, RAG systems can answer questions based on your specific documents by retrieving relevant information and generating contextually accurate responses.

**Perfect for:**
- 📚 Chatting with research papers and documentation
- 💼 Querying business documents and reports
- 📖 Interactive learning from textbooks
- 🔍 Building knowledge bases

## ✨ Features

- **📄 PDF Support** - Load and process PDF documents seamlessly
- **✂️ Smart Chunking** - Intelligent document splitting with overlap
- **🔍 Vector Search** - Fast similarity search using embeddings
- **🤖 Local LLM** - Privacy-first with Ollama (Llama 3.2)
- **💬 Interactive Chat** - Natural conversation interface
- **🆓 Completely Free** - No API costs, runs entirely on your machine
- **🔒 Private** - Your data never leaves your computer

## 🎬 Demo

```bash
$ python rag_system.py

=== Simple RAG System ===
Choose an option:
1. Load PDF file
2. Use sample text
3. Enter your own text
> 1

Enter PDF path: research_paper.pdf
✓ PDF loaded successfully!

Ask a question (or 'quit' to exit): What is the main conclusion?
🤖 Based on the document, the main conclusion is...
```

## 🏗️ Architecture

```
┌─────────────┐      ┌──────────────┐      ┌─────────────┐
│   Document  │─────▶│   Chunking   │─────▶│  Embedding  │
│   Loading   │      │   Strategy   │      │   Model     │
└─────────────┘      └──────────────┘      └─────────────┘
                                                    │
                                                    ▼
┌─────────────┐      ┌──────────────┐      ┌─────────────┐
│  Generated  │◀─────│     LLM      │◀─────│  ChromaDB   │
│   Answer    │      │   (Ollama)   │      │   Storage   │
└─────────────┘      └──────────────┘      └─────────────┘
                            ▲                      │
                            │                      │
                            └──────────────────────┘
                              Relevant Chunks
```

## 🚀 Installation

### Prerequisites

- Python 3.8 or higher
- 4GB+ RAM recommended
- Ollama installed on your system

### Step 1: Clone the Repository

```bash
git clone https://github.com/adiiirajjj/simple-rag-system.git
cd simple-rag-system
```

### Step 2: Install Python Dependencies

```bash
pip install -r requirements.txt
```

**Required packages:**
```txt
chromadb>=0.4.0
sentence-transformers>=2.2.0
PyPDF2>=3.0.0
ollama>=0.1.0
```

### Step 3: Install and Setup Ollama

```bash
# Visit https://ollama.ai for installation instructions

# After installation, pull the Llama 3.2 model
ollama pull llama3.2
```

### Step 4: Verify Installation

```bash
# Check if Ollama is running
ollama list

# You should see llama3.2 in the list
```

## 💻 Usage

### Basic Usage

1. **Start Ollama** (in a separate terminal):
```bash
ollama serve
```

2. **Run the RAG system**:
```bash
python rag_system.py
```

3. **Choose your input method**:
   - Option 1: Load a PDF document
   - Option 2: Use the built-in sample text
   - Option 3: Enter your own text manually

4. **Start asking questions!**

### Example Session

```python
# Load a document
> 1
Enter PDF path: ./documents/ml_paper.pdf

# Ask questions
Ask: What are the key findings?
Ask: How does the model architecture work?
Ask: What datasets were used?
```

## 🔧 How It Works

### 1. **Document Loading** 📥
The system reads PDF files or text input and extracts the content for processing.

### 2. **Chunking** ✂️
Documents are split into smaller, overlapping chunks (typically 500-1000 characters) to ensure context preservation while maintaining manageable sizes for the embedding model.

### 3. **Embedding** 🧮
Each chunk is converted into a dense vector representation using Sentence Transformers (`all-MiniLM-L6-v2`), capturing semantic meaning.

### 4. **Vector Storage** 💾
Embeddings are stored in ChromaDB, a vector database optimized for similarity search.

### 5. **Retrieval** 🔍
When you ask a question:
- Your query is embedded using the same model
- ChromaDB finds the most similar chunks (top-k retrieval)
- Relevant context is extracted

### 6. **Generation** ✍️
The retrieved chunks are sent to Ollama (Llama 3.2) along with your question to generate a contextually accurate answer.

## 📁 Project Structure

```
simple-rag-system/
│
├── rag_system.py          # Main RAG implementation
├── requirements.txt       # Python dependencies
├── README.md             # This file
│
├── documents/            # Place your PDFs here
│   └── sample.pdf
│
├── chroma_db/           # Vector database storage (auto-created)
│
└── .gitignore           # Git ignore file
```

## ⚙️ Configuration

You can customize the RAG system by modifying these parameters in `rag_system.py`:

```python
# Chunking parameters
CHUNK_SIZE = 500          # Characters per chunk
CHUNK_OVERLAP = 50        # Overlap between chunks

# Retrieval parameters
TOP_K = 3                 # Number of chunks to retrieve

# Model settings
EMBEDDING_MODEL = "all-MiniLM-L6-v2"
LLM_MODEL = "llama3.2"
```

## 🐛 Troubleshooting

### Ollama Connection Error
```
Error: Could not connect to Ollama
```
**Solution:** Ensure Ollama is running with `ollama serve`

### Memory Issues
```
Error: Out of memory
```
**Solution:** Reduce `CHUNK_SIZE` or use a smaller embedding model

### PDF Loading Error
```
Error: Could not read PDF
```
**Solution:** Ensure the PDF is not encrypted or corrupted

### Slow Response Times
- **Reduce** `TOP_K` to retrieve fewer chunks
- **Use** a faster LLM model (e.g., `llama3.2:1b`)
- **Optimize** chunk sizes

## 🗺️ Future Roadmap

- [ ] **Web Interface** - Streamlit/Gradio UI for easier interaction
- [ ] **Multi-Document Support** - Chat with multiple documents simultaneously
- [ ] **Advanced Chunking** - Semantic chunking and recursive splitting
- [ ] **Source Citations** - Show which document chunks were used
- [ ] **Conversation Memory** - Remember chat history across sessions
- [ ] **Hybrid Search** - Combine vector search with keyword search
- [ ] **Reranking** - Improve retrieval accuracy with cross-encoders
- [ ] **Export Conversations** - Save chat history as JSON/PDF
- [ ] **Docker Support** - Containerized deployment
- [ ] **Cloud Deployment** - Deploy on AWS/Azure/GCP

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

**Areas where help is needed:**
- UI/UX improvements
- Additional document format support (Word, Excel, etc.)
- Better error handling
- Performance optimizations
- Documentation improvements

## 📚 What I Learned

Building this project taught me:

- **RAG Architecture** - Understanding the complete pipeline from document ingestion to answer generation
- **Vector Databases** - Working with embeddings and similarity search using ChromaDB
- **LLM Integration** - Interfacing with local language models through Ollama
- **Document Processing** - Handling PDF parsing and text extraction
- **Chunking Strategies** - Balancing context preservation with chunk size
- **Embedding Models** - Using Sentence Transformers for semantic search
- **Python Best Practices** - Clean code structure and error handling

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👨‍💻 Author

**Aditya Raj**

- GitHub: [@adiiirajjj](https://github.com/adiiirajjj)
- Learning: AI/ML, Python, RAG Systems
- Interests: LLMs, Vector Databases, Semantic Search

---

⭐ **If you found this project helpful, please consider giving it a star!**

## 🙏 Acknowledgments

- [Ollama](https://ollama.ai) - For providing free local LLM inference
- [ChromaDB](https://www.trychroma.com/) - For the excellent vector database
- [Sentence Transformers](https://www.sbert.net/) - For semantic embeddings
- The open-source AI community for inspiration and resources

---

**Questions or suggestions?** Feel free to open an issue or reach out!