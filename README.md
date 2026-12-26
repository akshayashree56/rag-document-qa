# Retrieval-Augmented Question Answering (RAG)

## AI & Generative AI - Task 03

This project is a document-based question-answering application built using Python, Streamlit, and Sentence Transformers.

## Project Objective

To answer questions using information retrieved from documents rather than relying on the model's general knowledge.

## Features

- Loads local text documents
- Splits documents into overlapping chunks
- Generates embeddings using Sentence Transformers
- Retrieves relevant passages using cosine similarity
- Displays retrieved passages with source citations
- Returns a fallback message when no sufficiently relevant information is found

## Technologies Used

- Python
- Streamlit
- Sentence Transformers
- PyTorch

## Project Structure

rag-document-qa/
- app.py
- requirements.txt
- README.md
- documents/
  - clinic_info.txt

## Installation

1. Download or clone this repository.

2. Install the required libraries:

    pip install -r requirements.txt

3. Run the application:

    streamlit run app.py

4. Open the local URL displayed in your terminal.

## Example Questions

1. What are the clinic's opening hours?
2. What dental treatments are available?
3. How can patients book appointments?
4. Does the clinic provide free Wi-Fi?

## Expected Output

For relevant questions, the application displays retrieved passages from the documents and identifies their source.

If no sufficiently relevant passage is found, it displays:

"The answer is not in the provided documents."

## Design Decisions

- Used the all-MiniLM-L6-v2 embedding model for semantic retrieval.
- Used overlapping word chunks to preserve context.
- Used a cosine similarity threshold of 0.45 as an initial retrieval heuristic.
- Used a fictional dental clinic document for demonstration.

## Limitations

- Supports .txt documents only.
- Does not generate new answers using a language model.
- The similarity threshold does not guarantee that a retrieved passage answers the question.
- Requires model download on the first run.

## Submission

AI & Generative AI Internship - Task 03
