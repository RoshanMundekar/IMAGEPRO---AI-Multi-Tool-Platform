# AI Multi-Tool: Image Search, Generation, and Document Parsing

A powerful Flask-based web application that integrates computer vision and natural language processing to provide a suite of AI tools.

## 🚀 Features

### 1. 🔍 Image Search
- **Feature Extraction**: Uses pre-trained deep learning models (**EfficientNetB0**, **ResNet50**, **VGG19**) to extract high-dimensional feature vectors from images.
- **Similarity Matching**: Employs cosine similarity to find the most visually similar images from a trained dataset.
- **Custom Training**: Users can upload their own image folders and train the search engine on new datasets.

### 2. 🎨 Image Generation & Transformation
- **Text-to-Image**: Generate stunning images from text prompts using the **Prodia API** (Stable Diffusion).
- **Image-to-Image**: Transform existing images based on prompts and denoising strength.
- **Sketch Conversion**: Convert any photograph into a high-quality pencil sketch using OpenCV-based image processing.

### 3. 📄 Resume Parsing & Q&A
- **ATS Extractor**: Automatically parses resumes (PDF) into structured JSON data including contact info, skills, and experience using **GPT-3.5 Turbo**.
- **Resume Bot**: Ask specific questions about a resume's content and get accurate answers powered by **GPT-4**.

### 4. 🪪 Visiting Card Extraction
- **Digitalization**: Extract contact information from business cards (name, company, email, phone, etc.) using **EasyOCR** and **OpenAI**.
- **Structured Output**: Automatically formats extracted data into a clean, digital profile.

---

## 🛠️ Technology Stack

- **Framework**: Flask (Python)
- **Deep Learning**: TensorFlow, Keras (EfficientNetB0, ResNet50, VGG19)
- **Computer Vision**: OpenCV, Pillow, EasyOCR
- **NLP / LLM**: OpenAI API (GPT-3.5 Turbo, GPT-4)
- **Generative AI**: Prodia API (Stable Diffusion)
- **Document Processing**: PyMuPDF (fitz), pypdf

---

## 📥 Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd ImageSearchGenAi
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # Linux/macOS
   source venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Environment Setup**:
   Create a `.env` file in the root directory and add your API keys:
   ```env
   OPENAI_API_KEY=your_openai_api_key
   PRODIA_API_KEY=your_prodia_api_key
   ```

---

## 🚀 Running the App

1. **Start the Flask server**:
   ```bash
   python app.py
   ```
2. **Access the application**:
   Open your browser and navigate to `http://127.0.0.1:5000`

---

## 📂 Project Structure

- `app.py`: Main Flask application handling all routes and logic.
- `prodia_client.py`: Client for interacting with the Prodia Image Generation API.
- `model/`: Contains feature extractor implementations for different CNN architectures.
- `resumeparser.py`: Logic for parsing resumes into JSON.
- `rsu.py`: PDF text extraction and AI-driven Q&A logic.
- `extractorcard.py`: Visiting card OCR and data extraction logic.
- `static/`: Stores uploaded images, extracted features (`.npy`), CSS, and JS files.
- `templates/`: HTML templates for the web interface.

---

## 📝 Usage Notes

- **Model Selection**: You can switch between EfficientNetB0, ResNet50, and VGG19 for image search feature extraction.
- **Training**: For the Image Search to work, you must first "Train" a folder of images via the UI. This generates `.npy` feature files in `static/feature/`.
- **Logs**: Application logs are stored in `flask_app.log`.

---

## ⚖️ License
This project is licensed under the MIT License.
