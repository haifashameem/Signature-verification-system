# AI-Powered Signature Verification System

An intelligent biometric authentication system that performs signature registration and verification using deep learning-based feature extraction. The application generates unique embeddings from handwritten signatures and compares them using similarity metrics to determine authenticity, enabling fast and scalable local verification without relying on external cloud APIs.

## Features

* Signature registration and storage using unique user IDs
* Signature verification against previously registered samples
* Deep feature extraction using a pretrained ResNet-50 model
* Cosine similarity-based matching for authentication
* Local storage of biometric embeddings using SQLite
* Interactive web interface built with Streamlit

## System Workflow

### Registration

1. User uploads a reference signature.
2. The image undergoes preprocessing and normalization.
3. ResNet-50 extracts feature embeddings from the signature.
4. The generated embedding is stored in an SQLite database along with the user ID.

### Verification

1. User enters their ID and uploads a new signature sample.
2. The stored embedding is retrieved from the database.
3. A new embedding is generated for the uploaded signature.
4. Cosine similarity is computed between the stored and new embeddings.
5. The system returns a verification result based on a predefined threshold.

## Project Structure

```text
signature-verification/
│
├── data/
│   ├── reference/
│   └── test/
│
├── src/
│   ├── preprocess.py
│   ├── similarity.py
│   ├── database.py
│   └── app.py
│
├── requirements.txt
└── README.md
```

## Tech Stack

* Python
* PyTorch
* Torchvision
* OpenCV
* Pillow
* SQLite
* Streamlit

## Installation

```bash
git clone <repository-url>
cd signature-verification

python -m venv venv
source venv/bin/activate      # Linux/macOS
# or
venv\Scripts\activate         # Windows

pip install -r requirements.txt
```

## Running the Application

Launch the Streamlit interface using:

```bash
streamlit run src/app.py
```

The application provides two modules:

* **Registration** – Register new users by storing signature embeddings.
* **Verification** – Authenticate signatures by comparing them against stored templates.

## Future Improvements

* Signature-specific Siamese neural networks for improved accuracy
* Advanced image preprocessing techniques such as Otsu thresholding
* Migration to vector databases such as FAISS or pgvector for large-scale deployments
* Support for multiple reference signatures per user
* Enhanced security and audit logging for production environments

## Applications

* Secure user authentication
* Digital document verification
* Attendance systems
* Banking and financial authorization workflows
* Enterprise access control systems
