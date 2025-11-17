"""
Simple RAG System - Chat with Your PDF
Interactive Version - Easy to Use!
"""

import chromadb
from sentence_transformers import SentenceTransformer
import PyPDF2
import requests
import os

class SimpleRAG:
    def __init__(self):
        print("🚀 Initializing RAG System...")
        print("Loading embedding model (this may take a moment)...")
        self.embedding_model = SentenceTransformer('all-MiniLM-L6-v2')
        
        self.chroma_client = chromadb.Client()
        self.collection = self.chroma_client.create_collection(
            name="my_documents",
            metadata={"hnsw:space": "cosine"}
        )
        
        print("✓ RAG system ready!\n")
    
    def load_pdf(self, pdf_path):
        """Load and process a PDF file"""
        if not os.path.exists(pdf_path):
            print(f"❌ Error: File '{pdf_path}' not found!")
            return 0
        
        print(f"📄 Loading PDF: {pdf_path}")
        
        try:
            with open(pdf_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                text = ""
                for page in pdf_reader.pages:
                    text += page.extract_text()
            
            chunks = self._chunk_text(text, chunk_size=500)
            print(f"✂️  Split into {len(chunks)} chunks")
            
            print("🧠 Generating embeddings...")
            embeddings = self.embedding_model.encode(chunks)
            
            print("💾 Storing in vector database...")
            for i, (chunk, embedding) in enumerate(zip(chunks, embeddings)):
                self.collection.add(
                    documents=[chunk],
                    embeddings=[embedding.tolist()],
                    ids=[f"chunk_{i}"]
                )
            
            print(f"✓ PDF loaded successfully! ({len(chunks)} chunks stored)\n")
            return len(chunks)
            
        except Exception as e:
            print(f"❌ Error loading PDF: {str(e)}")
            return 0
    
    def load_text(self, text_content, source_name="text"):
        """Load plain text"""
        print(f"📝 Loading text from: {source_name}")
        
        chunks = self._chunk_text(text_content, chunk_size=500)
        print(f"✂️  Split into {len(chunks)} chunks")
        
        print("🧠 Generating embeddings...")
        embeddings = self.embedding_model.encode(chunks)
        
        print("💾 Storing in vector database...")
        for i, (chunk, embedding) in enumerate(zip(chunks, embeddings)):
            self.collection.add(
                documents=[chunk],
                embeddings=[embedding.tolist()],
                ids=[f"{source_name}_chunk_{i}"]
            )
        
        print(f"✓ Text loaded successfully! ({len(chunks)} chunks stored)\n")
        return len(chunks)
    
    def _chunk_text(self, text, chunk_size=500):
        """Split text into smaller chunks"""
        words = text.split()
        chunks = []
        current_chunk = []
        current_length = 0
        
        for word in words:
            current_chunk.append(word)
            current_length += len(word) + 1
            
            if current_length >= chunk_size:
                chunks.append(' '.join(current_chunk))
                current_chunk = []
                current_length = 0
        
        if current_chunk:
            chunks.append(' '.join(current_chunk))
        
        return chunks
    
    def ask(self, question, top_k=3):
        """Ask a question and get an answer"""
        print(f"\n{'='*60}")
        print(f"❓ Question: {question}")
        print(f"{'='*60}")
        
        question_embedding = self.embedding_model.encode([question])[0]
        
        results = self.collection.query(
            query_embeddings=[question_embedding.tolist()],
            n_results=top_k
        )
        
        context_chunks = results['documents'][0]
        context = "\n\n".join(context_chunks)
        
        print(f"📚 Found {len(context_chunks)} relevant chunks")
        print("🤖 Generating answer...\n")
        
        answer = self._generate_answer(question, context)
        
        print(f"💡 Answer:\n{answer}\n")
        
        return answer, context_chunks
    
    def _generate_answer(self, question, context):
        """Use Ollama to generate answer"""
        prompt = f"""Based on the following context, answer the question. If the answer is not in the context, say "I don't have enough information to answer that."

Context:
{context}

Question: {question}

Answer:"""
        
        try:
            response = requests.post(
                'http://localhost:11434/api/generate',
                json={
                    'model': 'llama3.2',
                    'prompt': prompt,
                    'stream': False
                },
                timeout=30
            )
            
            if response.status_code == 200:
                return response.json()['response']
            else:
                return "❌ Error: Could not generate answer. Make sure Ollama is running (ollama serve)"
                
        except Exception as e:
            return f"❌ Error: {str(e)}\nMake sure Ollama is running in another terminal (ollama serve)"
    
    def chat_mode(self):
        """Interactive chat mode"""
        print("\n" + "="*60)
        print("💬 CHAT MODE - Ask questions about your documents")
        print("="*60)
        print("Commands:")
        print("  - Type your question and press Enter")
        print("  - Type 'quit' or 'exit' to stop")
        print("="*60 + "\n")
        
        while True:
            try:
                question = input("You: ").strip()
                
                if question.lower() in ['quit', 'exit', 'q']:
                    print("\n👋 Goodbye!")
                    break
                
                if not question:
                    continue
                
                self.ask(question)
                
            except KeyboardInterrupt:
                print("\n\n👋 Goodbye!")
                break


def main():
    """Main function with menu"""
    print("\n" + "="*60)
    print("🤖 SIMPLE RAG SYSTEM")
    print("="*60 + "\n")
    
    rag = SimpleRAG()
    
    print("="*60)
    print("MENU: Choose an option")
    print("="*60)
    print("1. Load a PDF file")
    print("2. Load sample text (for testing)")
    print("3. Type your own text")
    print("="*60)
    
    choice = input("\nYour choice (1/2/3): ").strip()
    
    if choice == "1":
        # Load PDF
        pdf_path = input("\nEnter PDF file path: ").strip()
        chunks = rag.load_pdf(pdf_path)
        if chunks == 0:
            print("\n❌ Failed to load PDF. Exiting.")
            return
            
    elif choice == "2":
        # Load sample text
        sample_text = """
        Artificial Intelligence (AI) is the simulation of human intelligence by machines.
        Machine Learning is a subset of AI that allows systems to learn from data without being explicitly programmed.
        Deep Learning uses neural networks with multiple layers to learn complex patterns from large amounts of data.
        Natural Language Processing (NLP) helps computers understand, interpret and generate human language.
        Computer Vision enables machines to interpret and understand visual information from the world.
        RAG (Retrieval Augmented Generation) combines information retrieval with text generation to provide accurate answers.
        Python is the most popular programming language for AI and Machine Learning development.
        NumPy is a fundamental library for numerical computing in Python, essential for ML operations.
        """
        rag.load_text(sample_text, "ai_basics")
        
    elif choice == "3":
        # Type your own text
        print("\nEnter your text (press Enter twice when done):")
        lines = []
        while True:
            line = input()
            if line:
                lines.append(line)
            else:
                break
        
        text = "\n".join(lines)
        if text.strip():
            rag.load_text(text, "custom_text")
        else:
            print("❌ No text entered. Exiting.")
            return
    else:
        print("❌ Invalid choice. Exiting.")
        return
    
    # Start chat mode
    rag.chat_mode()


if __name__ == "__main__":
    main()