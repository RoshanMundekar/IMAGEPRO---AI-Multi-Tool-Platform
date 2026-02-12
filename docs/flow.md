# System Flow & Architecture

This document describes the internal logic flow and data movement within the AI Multi-Tool Suite.

## Application Logic Flow

```mermaid
graph TD
    A[User UI - Tailwind Dashboard] --> B{Service Selection}
    
    B -->|Image Gen| C[Generative Pipeline]
    B -->|Ingestion| D[Training Pipeline]
    B -->|Document Proc| E[LLM/OCR Pipeline]
    B -->|Search| F[Vector Matching]

    subgraph "Generative"
    C --> C1[Prodia API / Stable Diffusion]
    C --> C2[OpenAI DALL-E 2/3]
    C1 --> C3[Result Gallery]
    C2 --> C3
    end

    subgraph "Computer Vision"
    D --> D1[Bulk Storage]
    D1 --> D2[Feature Extraction - Keras/CNN]
    D2 --> D3[faiss/numpy Feature Store]
    
    F --> F1[Query Feature Vector]
    F1 --> F2[Cosine Similarity Search]
    F2 --> F3[Ranked Results UI]
    end

    subgraph "Intelligent Documents"
    E --> E1[PyPDF2/OCR Extraction]
    E1 --> E2[GPT-4 context Injection]
    E2 --> E3[Structured JSON / Answer]
    end
```

## Data Ingestion Flow

1.  **Frontend**: User selects a dataset folder and uploads multiple images.
2.  **Server**: Flask saves images to `static/uploads/`.
3.  **Preprocessing**: Images are resized and normalized for the selected CNN (e.g., VGG19).
4.  **Inference**: The model extracts the bottleneck feature vector (embedding).
5.  **Storage**: Vectors are saved to `.npy` files and indexed in the feature store.
6.  **Search**: When a user searches, the same model extracts the query vector, which is compared against the stored index using Cosine Similarity.
