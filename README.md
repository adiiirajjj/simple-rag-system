 Simple RAG System

A Retrieval Augmented Generation (RAG) system built from scratch using Python. Chat with your documents using AI!

 Features

- Load PDF documents
- Smart document chunking
- Vector similarity search
- Local LLM integration (Ollama)
- Interactive chat interface
- 100% free and runs locally

 Tech Stack

- ChromaDB - Vector database
- Sentence Transformers - Text embeddings
- Ollama - Local LLM (Llama 3.2)
- Python - Core language

 Installation

1. Clone the repository:
```bash
git clone https://github.com/adiiirajjj/simple-rag-system.git
cd simple-rag-system
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Install Ollama:
```bash
# Visit https://ollama.ai for installation
ollama pull llama3.2
```

 Usage

1. Start Ollama:
```bash
ollama serve
```

2. Run the RAG system:
```bash
python rag_system.py
```

3. Choose an option:
   - Load PDF
   - Use sample text
   - Type your own text

4. Ask questions!

 How It Works

1. Document Loading - Reads PDFs or text
2. Chunking - Splits into manageable pieces
3. Embedding - Converts text to vectors
4. Storage - Saves in ChromaDB vector database
5. Retrieval - Finds relevant chunks for queries
6. Generation - LLM creates answers from context

 Future Improvements

- [ ] Web interface
- [ ] Multiple document support
- [ ] Better chunking strategies
- [ ] Source citations
- [ ] Conversation memory

 What I Learned

- RAG architecture and implementation
- Vector databases and embeddings
- LLM integration
- Document processing

 Contributing

Feel free to open issues or submit PRs!

 License

MIT License

 Author

  Aditya Raj
- GitHub: [adiiirajjj](https://github.com/adiiirajjj)
- Learning: AI/ML, Python, RAG Systems