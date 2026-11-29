Task 03 – RAG Document Assistant

Project Description

This project is a Retrieval-Augmented Generation (RAG) document assistant prototype. It accepts PDF documents, extracts text, divides the text into smaller chunks, and retrieves relevant information based on user questions.

Technologies Used

- Python
- Google Colab
- Sentence Transformers
- PyPDF
- NumPy

How It Works

1. Upload a PDF document.
2. Extract text from the PDF.
3. Split the text into smaller chunks.
4. Generate embeddings using the "all-MiniLM-L6-v2" model.
5. Compare the question embedding with document embeddings.
6. Retrieve the top 3 relevant chunks.
7. Display the retrieved information with its source and relevance score.
8. If the relevance score is below the threshold, report that the information was not found.

Evaluation Results

Test Question| Result| Score
What is Python?| Answer Found| 0.681
Who created Python?| Answer Found| 0.644
What are Python data types?| Answer Found| 0.725
Who invented JavaScript?| Not Found| 0.245

Features

- PDF text extraction
- Text chunking
- Semantic search using embeddings
- Relevant passage retrieval
- Source identification
- Basic unavailable-information detection

How to Run

1. Open the notebook in Google Colab.
2. Run the cells in order.
3. Upload a PDF document.
4. Enter questions about the document.
5. View the retrieved passages and source information.

Conclusion

This project demonstrates the basic retrieval pipeline of a document-based question-answering system using Python and semantic embeddings.
