# Use Case Documentation

This document outlines the primary use cases for the AI Multi-Tool Suite and the interactions between different actors and the system.

## Use Case Diagram

```mermaid
useCaseDiagram
    actor "Admin User" as Admin
    actor "Designer/Creative" as Designer
    actor "HR Professional" as HR
    actor "General User" as User

    package "AI Multi-Tool System" {
        usecase "Generate Artwork" as UC1
        usecase "Search for Similar Images" as UC2
        usecase "Parse Resumes (ATS)" as UC3
        usecase "Extract Business Card Data" as UC4
        usecase "Train Custom Models" as UC5
        usecase "Upload Bulk Dataset" as UC6
    }

    User --> UC1
    User --> UC2
    Designer --> UC1
    Designer --> UC2
    HR --> UC3
    HR --> UC4
    Admin --> UC5
    Admin --> UC6
    Admin --> UC1
```

## Detailed Use Cases

### 1. Image Generation (UC1)
*   **Actor**: User / Designer
*   **Description**: The user enters a text prompt or uploads an image to generate new visual content using Stable Diffusion or DALL-E models.
*   **Goal**: Create high-quality visual assets for marketing, art, or prototyping.

### 2. Image Similarity Search (UC2)
*   **Actor**: User / General User
*   **Description**: A user uploads an image and the system finds the most visually similar images from the trained internal dataset.
*   **Goal**: Locate products, assets, or references based on visual cues rather than keywords.

### 3. Resume Intelligence (UC3)
*   **Actor**: HR Professional
*   **Description**: Upload a PDF resume and receive a structured JSON object containing candidates' skills, experience, and contact info, or ask natural language questions about the profile.
*   **Goal**: Drastically reduce time spent on manual resume screening.

### 4. Card Data Extraction (UC4)
*   **Actor**: General User / HR
*   **Description**: Scan or upload a business card to automatically populate a digital contact form.
*   **Goal**: Rapidly digitize physical networking materials.

### 5. Neural Training (UC5 & UC6)
*   **Actor**: Admin User
*   **Description**: Upload large batches of images into specific categories and trigger a training sequence to compute feature embeddings using architectures like VGG19 or EfficientNet.
*   **Goal**: Maintain and update the visual search engine with new data.
