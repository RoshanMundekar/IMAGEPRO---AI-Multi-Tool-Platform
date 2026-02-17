# IMAGEPRO - AI Multi-Tool Platform

A comprehensive Flask-based web application that integrates computer vision, natural language processing, and generative AI to provide a powerful suite of AI-powered tools for images, documents, and video generation.

![Demo](docs/45.gif)

---

## 🚀 Features

### 1. 🔍 Image Search
- **Feature Extraction**: Uses pre-trained deep learning models (**EfficientNetB0**, **ResNet50**, **VGG19**) to extract high-dimensional feature vectors from images.
- **Similarity Matching**: Employs cosine similarity to find the most visually similar images from a trained dataset.
- **Custom Training**: Users can upload their own image folders and train the search engine on new datasets.

### 2. 🎨 Image Generation & Transformation
- **Text-to-Image**: Generate stunning images from text prompts using the **Prodia API** (Stable Diffusion).
- **Image-to-Image**: Transform existing images based on prompts and denoising strength.
- **Sketch Conversion**: Convert any photograph into a high-quality pencil sketch using OpenCV-based image processing.

### 3. �️ Image Caption Generator (NEW!)
- **AI-Powered Captioning**: Upload images and get descriptive AI-generated captions
- **Drag-and-Drop Interface**: Easy file upload with real-time preview
- **Copy & Download**: Export captions to clipboard or text file
- **Multiple Formats**: Supports JPG, PNG, GIF, WebP

### 4. 🎬 Video Generation (NEW!)
- **Project-Based Creation**: Generate videos from project titles and descriptions
- **Customizable Settings**: Choose duration, style (Modern, Creative, Minimal, Dynamic), and output format
- **Multiple Formats**: Export as MP4, WebM, or AVI
- **Preview & Download**: Watch generated videos and download instantly

### 5. �📄 Resume Parsing & Q&A
- **ATS Extractor**: Automatically parses resumes (PDF) into structured JSON data including contact info, skills, and experience using **GPT-3.5 Turbo**.
- **Resume Bot**: Ask specific questions about a resume's content and get accurate answers powered by **GPT-4**.

### 6. 🪪 Visiting Card Extraction
- **Digitalization**: Extract contact information from business cards (name, company, email, phone, etc.) using **EasyOCR** and **OpenAI**.
- **Structured Output**: Automatically formats extracted data into a clean, digital profile.

### 7. 🔐 User Authentication
- **Secure Login & Registration**: Full user authentication system with password hashing
- **Session Management**: Persistent login sessions with Flask sessions
- **Responsive UI**: Modern glass-morphism design with mobile-friendly navbar

---

## 🛠️ Technology Stack

- **Framework**: Flask (Python)
- **Database**: MySQL with PyMySQL
- **Deep Learning**: TensorFlow, Keras (EfficientNetB0, ResNet50, VGG19)
- **Computer Vision**: OpenCV, Pillow, EasyOCR
- **NLP / LLM**: OpenAI API (GPT-3.5 Turbo, GPT-4, GPT-4 Vision)
- **Generative AI**: Prodia API (Stable Diffusion)
- **Document Processing**: PyMuPDF (fitz), pypdf
- **Frontend**: Tailwind CSS, Font Awesome, Vanilla JavaScript

---

## 📥 Installation

### Prerequisites
- Python 3.8+
- MySQL Server
- OpenAI API Key
- Prodia API Key

### Setup Steps

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd ai-tools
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

4. **Database Setup**:
   - Ensure MySQL is running on your machine
   - Update database credentials in `dbconfig1/db_config.py`:
     ```python
     DB_CONFIG = {
         'host': 'localhost',
         'user': 'root',
         'password': 'root',  # Your MySQL password
         'database': 'ai_tools_db',
         'charset': 'utf8'
     }
     ```
   - The database and tables will be created automatically on first run

5. **Environment Setup**:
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

3. **Create an account**:
   - Click "Create Account" on the login page
   - Fill in username, email, and password
   - Login with your credentials

---

## 📂 Project Structure

```
ai-tools/
├── app.py                      # Main Flask application
├── prodia_client.py           # Prodia API client
├── dbconfig1/                 # Database configuration
│   ├── db_config.py          # Database connection settings
│   ├── db_init.py            # Database initialization
│   └── db_operations.py      # CRUD operations
├── model/                     # Feature extractors
│   ├── efficientnet.py
│   ├── resnet.py
│   └── vgg19.py
├── resumeparser.py           # Resume parsing logic
├── rsu.py                    # Resume Q&A logic
├── extractorcard.py          # Business card extraction
├── static/                   # Static assets
│   ├── uploads/             # User uploaded files
│   ├── feature/             # Extracted features (.npy)
│   └── generated/           # Generated images/videos
├── templates/                # HTML templates
│   ├── base.html            # Base template with navbar
│   ├── login.html           # Login page
│   ├── register.html        # Registration page
│   ├── index.html           # Dashboard
│   ├── image_caption.html   # Image captioning
│   ├── video_generation.html # Video generation
│   └── ...                  # Other feature pages
└── docs/                     # Documentation and media
    └── 45.gif               # Demo GIF
```

---

## 📝 Usage Guide

### Image Search
1. Navigate to **Image Search** from the dashboard
2. Upload images to train the model
3. Search for similar images using a query image

### Image Generation
1. Click **Image Generation** on the dashboard
2. Enter a text prompt describing your desired image
3. Adjust settings (model, steps, sampling method)
4. Click "Generate" and wait for the AI to create your image

### Image Caption Generator
1. Go to **Image To Caption** from the dashboard
2. Drag and drop an image or click to browse
3. Click "Generate Caption"
4. Copy or download the AI-generated caption

### Video Generation
1. Select **Video Generation** from the dashboard
2. Enter your project title and description
3. Choose duration, style, and format
4. Click "Generate Video"
5. Preview and download your video

### Resume Analysis
1. Upload a PDF resume
2. View the automatically extracted structured data
3. Or use the Q&A bot to ask specific questions

### Business Card Scanner
1. Upload an image of a visiting card
2. View the extracted contact information
3. Export the digitalized data

---

## 🎨 UI Features

- **Modern Design**: Premium glass-morphism effects and gradient backgrounds
- **Responsive Layout**: Mobile-first design that works on all devices
- **Dark Mode Ready**: Designed with accessibility and modern aesthetics
- **Smooth Animations**: Micro-interactions and hover effects for better UX
- **Hamburger Menu**: Mobile-friendly navigation on smaller screens

---

## 🔒 Security Features

- **Password Hashing**: Uses Werkzeug's secure password hashing
- **Login Required**: Protected routes require authentication
- **Session Management**: Secure Flask sessions
- **SQL Injection Protection**: Parameterized queries with PyMySQL
- **File Validation**: Server-side file type and size validation

---

## 🚧 Future Enhancements

- [ ] Integrate OpenAI GPT-4 Vision API for advanced image captioning
- [ ] Add video synthesis API for actual video generation
- [ ] Implement user profile management
- [ ] Add admin dashboard for user management
- [ ] Support batch processing for images
- [ ] Add API endpoints for programmatic access
- [ ] Implement caching for faster recurring operations
- [ ] Add progress tracking for long-running tasks

---

## 📊 API Integration

### Current APIs
- **OpenAI**: GPT-3.5 Turbo, GPT-4 for text processing and Q&A
- **Prodia**: Stable Diffusion models for image generation
- **EasyOCR**: Text extraction from images

### Planned APIs
- **OpenAI GPT-4 Vision**: For advanced image understanding
- **Runway/Synthesia**: For AI video generation
- **ElevenLabs**: For voice synthesis in videos

---

## 📝 Notes

- **Model Selection**: You can switch between EfficientNetB0, ResNet50, and VGG19 for image search feature extraction.
- **Training**: For the Image Search to work, you must first "Train" a folder of images via the UI. This generates `.npy` feature files in `static/feature/`.
- **Logs**: Application logs are stored in `flask_app.log`.
- **Database**: Automatically initializes on first run. Check `db_init.py` for schema details.

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

---

## ⚖️ License

This project is licensed under the MIT License.

---

## 👨‍💻 Author

**Algorisys Technologies**

For questions or support, please open an issue on GitHub.
