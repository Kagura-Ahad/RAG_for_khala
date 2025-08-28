# RAG for Khala

A simple Retrieval-Augmented Generation (RAG) pipeline for answering questions about Moodle (LMS).

## Project Motivation

This project was created to help my aunt, who needed to research Moodle (an open-source Learning Management System) but was unsure where to start. She was concerned that generative AI models might not have access to all the information available on the internet about Moodle. To address this, I built a dummy RAG system that scrapes Moodle documentation and enables a generative AI to answer any question about Moodle using the most relevant context.

## Features

- **Web Scraping**: Collects and stores raw Moodle documentation.
- **Vector Store**: Indexes the scraped documents for efficient retrieval.
- **RAG Pipeline**: Answers user queries by retrieving relevant context and generating responses.

## Repository Structure

```
model_download.py           # Script to download or set up the language model
moodle_docs_raw.json        # Raw scraped Moodle documentation
moodle_RAG.ipynb            # Main notebook demonstrating the RAG pipeline
moodleScraper.ipynb         # Notebook for scraping Moodle documentation
vectorstore/
    db_faiss/
        index.faiss         # FAISS vector index
        index.pkl           # Pickle file for vector index metadata
```

## How It Works

1. **Scraping**: Use `moodleScraper.ipynb` to scrape Moodle documentation and save it as `moodle_docs_raw.json`.
2. **Indexing**: The documents are embedded and indexed using FAISS for fast similarity search.
3. **RAG Pipeline**: The main notebook (`moodle_RAG.ipynb`) demonstrates how to retrieve relevant context from the vector store and use a language model to answer questions about Moodle.

## Getting Started

### Prerequisites
- Python 3.8+
- Jupyter Notebook
- Required Python packages (see below)

### Installation
1. Clone the repository:
   ```powershell
   git clone https://github.com/Kagura-Ahad/RAG_for_khala.git
   cd RAG_for_khala
   ```
2. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```

### Usage
1. Run `moodleScraper.ipynb` to scrape and save Moodle documentation.
2. Run `model_download.py` if a model download/setup is required.
3. Open and run `moodle_RAG.ipynb` to interact with the RAG pipeline and ask questions about Moodle.

## Customization
- You can adapt the scraper to target other documentation sources.
- The RAG pipeline can be extended to use different embedding models or LLMs.

## Limitations
- This is a simple, proof-of-concept RAG system.
- The quality of answers depends on the coverage and quality of the scraped documentation.

## License
This project is for educational and personal use.

## Acknowledgements
- [Moodle](https://moodle.org/) for the documentation
- [FAISS](https://github.com/facebookresearch/faiss) for vector search
- [OpenAI](https://openai.com/) for language models

---

*Made for my aunt (Khala) to make Moodle research easier!*
