🎥 AI Video Assistant | Generative AI & RAG

An AI-powered video assistant designed to transform video content into searchable, understandable and interactive information. The application processes audio, generates transcripts and summaries, and enables users to ask questions about content using Retrieval-Augmented Generation (RAG).

🚀 Overview

The AI Video Assistant integrates audio processing, speech-to-text transcription, summarization and retrieval-based question answering into a modular Python application.

It leverages Generative AI concepts and LLM-powered workflows to make information extraction and interaction with video content more efficient.

✨ Key Features

- 🎙️ Audio Processing: Processes audio for transcription and downstream analysis.
- 📝 Speech Transcription: Converts speech into text using Whisper and Deepgram.
- 📄 Summarization: Generates concise summaries from extracted content.
- 💬 Context-Based Question Answering: Allows users to query processed content through a RAG pipeline.
- 🔍 Semantic Retrieval: Retrieves relevant information from stored content.
- 🧩 Modular Architecture: Separates extraction, transcription, summarization, vector storage and retrieval logic.

🛠️ Tech Stack

Technology| Purpose
Python| Core application development
Whisper| Speech-to-text transcription
Deepgram API| Cloud-based speech transcription
LangChain / LLM components| AI workflow and language-model integration, where implemented
Vector Store| Storage and retrieval of embedded content
Git & GitHub| Version control

🏗️ Architecture

              Video / Audio Content
                       │
                       ▼
               Content Extraction
                       │
                       ▼
                Audio Processing
                       │
                       ▼
                 Transcription
              (Whisper / Deepgram)
                       │
                       ▼
                 Text Content
                 ┌─────┴─────┐
                 ▼           ▼
           Summarization   Chunking
                              │
                              ▼
                       Vector Storage
                              │
                              ▼
                        User Query
                              │
                              ▼
                      Context Retrieval
                              │
                              ▼
                       RAG / LLM
                              │
                              ▼
                       AI Response

📂 Project Structure

AI-Video-Assistant/
│
├── core/
│   ├── extractor.py
│   ├── rag_engine.py
│   ├── summarizer.py
│   ├── transcriber.py
│   └── vector_store.py
│
├── utils/
│   └── audio_processor.py
│
├── downloads/
├── vector_db/
│
├── app.py
├── main.py
├── test.py
├── Requirements.txt
├── .gitignore
└── .env

⚙️ Installation

Clone the repository

git clone https://github.com/Pragyanmoharana/AI-Video-Assistant.git

Navigate to the project

cd AI-Video-Assistant

Create a virtual environment

python -m venv venv

Activate the virtual environment

Windows:

venv\Scripts\activate

Linux / macOS:

source venv/bin/activate

Install dependencies

pip install -r Requirements.txt

🔐 Environment Configuration

Create a ".env" file in the root directory and configure your API credentials.

DEEPGRAM_API_KEY=your_api_key_here

Add any additional API keys required by your implementation.

«Never expose API keys or commit your ".env" file to GitHub.»

▶️ Running the Application

Run the appropriate entry point for your application:

python app.py

🧠 Generative AI Concepts Implemented

- Large Language Model integration
- Prompt-based AI workflows
- Audio-to-text processing
- Text summarization
- Retrieval-Augmented Generation (RAG)
- Semantic search and retrieval
- Modular AI pipeline design

🔮 Future Enhancements

- Support for additional video platforms
- Improved conversational memory
- More advanced semantic search
- Enhanced user interface
- Optimized processing for long videos

👩‍💻 Author

Pragyan Bharati Maharana

GitHub: "Pragyanmoharana" (https://github.com/Pragyanmoharana)

---

⭐ If you find this project interesting, feel free to explore the repository.
