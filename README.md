# 🛡️ PII Sentinel: Advanced Privacy Protection System

[![Build Status](https://img.shields.io/badge/build-passing-brightgreen?style=for-the-badge)](https://github.com/Nrusingha77/PII-Detector)
[![Python Version](https://img.shields.io/badge/python-3.9%2B-blue?style=for-the-badge&logo=python)](https://www.python.org/)
[![Node Version](https://img.shields.io/badge/node-18%2B-green?style=for-the-badge&logo=nodedotjs)](https://nodejs.org/)
[![React](https://img.shields.io/badge/frontend-React-61DAFB?style=for-the-badge&logo=react)](https://reactjs.org/)
[![ML Model](https://img.shields.io/badge/model-Word2Vec-yellow?style=for-the-badge)](https://radimrehurek.com/gensim/)

> **"Data privacy is not an option; it is a necessity."**

## 🚀 Project Overview

**PII Sentinel** is a high-performance, full-stack application designed to detect, classify, and redact **Personally Identifiable Information (PII)** from unstructured text streams. Unlike simple regex-based filters, this system leverages **Natural Language Processing (NLP)** and **Vector Embeddings (Word2Vec)** to understand semantic context, ensuring high precision and recall in identifying sensitive entities like names, addresses, and credentials.

This project demonstrates a **hybrid microservices architecture**, orchestrating a React frontend, an Express.js API gateway, and a high-throughput FastAPI inference engine.

---

## 🛠️ Technical Architecture & Stack

This system is built on a decoupled architecture to ensure scalability and separation of concerns.

### 🧠 **The Brain (Machine Learning & Data)**
*   **Algorithm**: Word2Vec (Skip-gram/CBOW) for semantic vectorization.
*   **Libraries**: `Gensim`, `NumPy`, `Pandas`, `Scikit-learn`.
*   **Data Pipeline**: Custom ETL scripts for cleaning, tokenizing, and augmenting datasets.
*   **Model Artifacts**: Serialized `.npy` vectors and `.model` binaries for rapid inference loading.

### 🔌 **The Backend (Microservices)**
*   **Inference Service (Python/FastAPI)**: Handles heavy computational loads, model loading, and vector similarity calculations. Utilizes `uvicorn` for asynchronous request handling.
*   **API Gateway (Node.js/Express)**: Manages rate limiting, request validation, and routing between the client and the ML engine.

### 💻 **The Frontend (Client)**
*   **Framework**: React.js.
*   **UX**: Real-time text analysis dashboard with highlighting and redaction previews.

---

## ✨ Key Features

*   **Context-Aware Detection**: Utilizes high-dimensional vector spaces to detect PII based on context rather than just pattern matching.
*   **Data Augmentation Pipeline**: Includes scripts to synthetically expand training datasets, improving model robustness against rare PII formats.
*   **Low-Latency Inference**: Optimized `.npy` memory mapping allows for millisecond-level response times during text analysis.
*   **Scalable Design**: The separation of the Express API and FastAPI model server allows independent scaling of I/O-bound and CPU-bound tasks.

---

## 📂 Repository Structure

```bash
PII-Detector/
├── backend/
│   ├── data/                # Training datasets (ETL pipeline targets)
│   ├── models/              # Serialized Word2Vec models & vector artifacts
│   ├── fastapi-app/         # Python ML Inference Server
│   └── express-api/         # Node.js API Gateway
├── pii-frontend/            # React Client Application
└── README.md                # You are here
```

---

## ⚡ Getting Started

### Prerequisites
*   Python 3.9+
*   Node.js 16+
*   Git LFS (for handling large model files)

### 1. Installation
Clone the repository and pull large file objects:
```bash
git clone https://github.com/Nrusingha77/PII-Detector.git
cd PII-Detector
```

### 2. Backend Setup (FastAPI)
Initialize the Python environment and install ML dependencies:
```bash
cd backend/fastapi-app
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt
```

### 3. API Gateway Setup (Express)
Install Node.js dependencies:
```bash
cd ../express-api
npm install
```

### 4. Running the System
You can run the services concurrently.

**Start the ML Engine:**
```bash
# Inside backend/fastapi-app
uvicorn main:app --reload --port 8000
```

**Start the API Gateway:**
```bash
# Inside backend/express-api
npm start
```

---

## 📊 Model Training & Data Flow

The core intelligence of PII Sentinel relies on a custom training pipeline:

1.  **Ingestion**: Raw data is loaded and sanitized.
2.  **Preprocessing**: Text is normalized, tokenized, and stop-words are removed.
3.  **Augmentation**: Synthetic PII injection increases dataset diversity.
4.  **Vectorization**: The Word2Vec model trains on the corpus, generating dense vector representations.
5.  **Inference**: Incoming text is mapped to this vector space to identify clusters of sensitive information.

---

<div align="center">
  <sub>Built with ❤️ by Nrusingha77. Protecting identity, one byte at a time.</sub>
</div>