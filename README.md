# IMAGEPRO — AI Multi-Tool Platform

> A Flask-based web application that bundles multiple AI-powered image and video tools into a single platform. It supports image search, image generation, visiting card extraction, image captioning, sketch conversion, PDF research assistance, and AI video generation using Manim.

<p align="center">
  <img src="docs/imagepro.gif" alt="IMAGEPRO Demo" width="100%" />
</p>

---

## Table of Contents

1. [Features Overview](#features-overview)
2. [Project Structure](#project-structure)
3. [Tech Stack & Dependencies](#tech-stack--dependencies)
4. [Environment Variables](#environment-variables)
5. [Database Setup](#database-setup)
6. [Authentication System](#authentication-system)
7. [Feature Modules](#feature-modules)
   - [Image Search (Visual Similarity)](#1-image-search-visual-similarity)
   - [Image Generation](#2-image-generation)
   - [Image Captioning](#3-image-captioning)
   - [Visiting Card Data Extraction](#4-visiting-card-data-extraction)
   - [Image to Sketch Conversion](#5-image-to-sketch-conversion)
   - [PDF Research Assistant](#6-pdf-research-assistant)
   - [AI Video Generation](#7-ai-video-generation)
8. [API Reference](#api-reference)
9. [ML Models (Feature Extractors)](#ml-models-feature-extractors)
10. [Video Generation Pipeline (`yt_model`)](#video-generation-pipeline-yt_model)
11. [Database Layer (`dbconfigs`)](#database-layer-dbconfigs)
12. [Source Modules (`src`)](#source-modules-src)
13. [Running the Application](#running-the-application)
14. [File Storage Layout](#file-storage-layout)

---

## Features Overview

| Feature | Description | AI Service Used |
|---|---|---|
| **Image Search** | Upload an image, find visually similar images | CNN Feature Extraction (TensorFlow) |
| **Image Generation** | Text-to-image and image-to-image generation | Prodia API + OpenAI DALL-E |
| **Image Captioning** | AI-generated description of any image | Google Gemini 2.5 Flash |
| **Card Extraction** | Extract structured contact info from visiting cards | EasyOCR + Groq LLM |
| **Image to Sketch** | Convert any photo into a pencil sketch | OpenCV (no external API) |
| **PDF Research** | Upload PDF and ask questions about it | OpenAI GPT |
| **AI Video Generation** | Generate educational video from a topic using narration + Manim animations | Groq/OpenAI LLM + Resemble AI TTS + Manim |

---

## Project Structure

```
ai-tools/
├── app.py                      # Main Flask application (all routes)
├── requirements.txt            # Python dependencies
├── .env                        # Environment variables (not committed)
├── .gitignore                  # Git ignore rules
├── model.txt                   # Stores the currently selected ML model name
├── feature.txt                 # Stores enabled feature names for the sidebar
├── generated_video.py          # LLM-generated Manim scene code (auto-created)
├── debug_trace.txt             # Debug log for video generation runs
│
├── src/                        # Core AI service modules
│   ├── image_caption.py        # Gemini-based image captioning
│   ├── prodia_client.py        # Prodia v2 API image generation client
│   ├── extractorcard.py        # OCR + Groq-based visiting card extractor
│   └── image_genration.py      # (Auxiliary image generation helper)
│
├── model/                      # CNN Feature Extractor wrappers
│   ├── EfficientNetB0.py       # EfficientNetB0 extractor
│   ├── ResNet50.py             # ResNet50 extractor
│   └── VGG19.py                # VGG19 extractor
│
├── yt_model/                   # AI video generation pipeline
│   ├── flow.py                 # PocketFlow pipeline builder
│   ├── nodes.py                # Pipeline nodes (agents/steps)
│   ├── utils.py                # LLM call helpers, TTS, audio utils
│   └── prompts.py              # System prompts for all LLM steps
│
├── dbconfigs/                  # MySQL database layer
│   ├── __init__.py
│   ├── db_config.py            # Connection configuration
│   ├── db_init.py              # Schema auto-initialization
│   └── db_operations.py        # CRUD operations (users)
│
├── templates/                  # Jinja2 HTML templates
│   ├── base.html               # Base layout with sidebar navigation
│   ├── index.html              # Dashboard / home
│   ├── login.html              # Login page
│   ├── register.html           # Registration page
│   ├── generate.html           # Image generation form
│   ├── result.html             # Image generation results
│   ├── search.html             # Image similarity search
│   ├── upload.html             # Image upload for training
│   ├── train_similar.html      # Model training UI
│   ├── image_caption.html      # Image captioning tool
│   ├── card.html               # Visiting card extractor
│   ├── sketch.html             # Image to sketch
│   ├── video_generation.html   # AI video generation UI
│   └── Research.html           # PDF Q&A tool
│
├── static/
│   ├── uploads/                # Temporary uploaded images
│   ├── UploadImages/           # Training image dataset folder
│   ├── feature/                # Saved .npy feature vectors per model
│   ├── featureimg/             # Mirror of training images for search results
│   ├── style/                  # CSS stylesheets
│   ├── js/                     # Frontend JavaScript
│   └── icons/                  # UI icons
│
├── audio/                      # Generated voice-over WAV files
└── medias/                     # Manim-rendered video output
    └── videos/
        └── generated_video/    # Final MP4 output from Manim
```

---

## Tech Stack & Dependencies

### Backend
- **Python 3.x**
- **Flask** — Web framework
- **PyMySQL** — MySQL database driver
- **Werkzeug** — Password hashing, file uploads
- **python-dotenv** — Environment variable management

### AI / ML Libraries
- **TensorFlow / Keras** — CNN-based feature extraction (EfficientNetB0, ResNet50, VGG19)
- **scikit-learn** — Cosine similarity for image search
- **OpenCV (cv2)** — Sketch conversion, image processing
- **Pillow (PIL)** — Image handling
- **EasyOCR** — Optical character recognition for card data extraction
- **google-generativeai** — Google Gemini API for image captioning
- **openai (0.28)** — OpenAI DALL-E image generation and GPT Q&A

### External APIs
| API | Used For | Key Variable |
|---|---|---|
| Google Gemini 2.5 Flash | Image captioning | `GOOGLE_API_KEY` |
| Groq LLM | Card extraction, video script generation | `GROQ_API_KEY` |
| Prodia v2 | Image generation (text-to-image, img-to-img) | `PRODIA_TOKEN` |
| OpenAI | DALL-E image generation, PDF Q&A | `OPENAI_API_KEY` |
| Resemble AI TTS | Voice-over generation for videos | (configured in `utils.py`) |

### Video Generation Stack
- **PocketFlow** — Lightweight agentic pipeline framework
- **Manim** — Mathematical animation engine for rendering videos
- **Resemble AI TTS** — Voice-over generation

---

## Environment Variables

Create a `.env` file in the project root with the following:

```env
# Flask
SECRET_KEY=your-secret-key-here

# Database
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=your_db_password
DB_NAME=ai_tools_db

# AI APIs
GOOGLE_API_KEY=your-google-gemini-api-key
GROQ_API_KEY=your-groq-api-key
OPENAI_API_KEY=your-openai-api-key
PRODIA_TOKEN=your-prodia-token
```

---

## Database Setup

The application uses **MySQL** via PyMySQL. The database is **auto-initialized on startup** via `dbconfigs/db_init.py`.

### Users Table Schema

```sql
CREATE TABLE IF NOT EXISTS users (
    id            INT AUTO_INCREMENT PRIMARY KEY,
    username      VARCHAR(80)  NOT NULL UNIQUE,
    email         VARCHAR(120) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    created_at    DATETIME,
    last_login    DATETIME
);
```

> **Note:** Ensure MySQL server is running before starting the Flask app. The app will print `[SUCCESS] Database initialized successfully!` or `[FAILED]` on startup.

### Database Operations (`dbconfigs/db_operations.py`)

| Function | Description |
|---|---|
| `create_user(username, email, password_hash)` | Insert new user, returns user ID |
| `get_user_by_email(email)` | Fetch user dict by email |
| `get_user_by_username(username)` | Fetch user dict by username |
| `get_user_by_id(user_id)` | Fetch user dict by ID |
| `update_last_login(user_id)` | Update last login timestamp |
| `check_email_exists(email)` | Returns `True` if email is registered |
| `check_username_exists(username)` | Returns `True` if username is taken |

---

## Authentication System

Routes are protected by the `@login_required` decorator defined in `app.py`. It checks for `user_id` in the Flask session. Unauthenticated users are redirected to `/login`.

| Route | Method | Description |
|---|---|---|
| `/login` | GET, POST | Login with email + password |
| `/register` | GET, POST | Create new account |
| `/logout` | GET | Clear session and redirect to login |

- Passwords are hashed using **Werkzeug's `generate_password_hash`**.
- Sessions are permanent with a **24-hour lifetime**.

---

## Feature Modules

### 1. Image Search (Visual Similarity)

Find visually similar images from an uploaded dataset using CNN feature vectors and cosine similarity.

**Routes:**
- `GET/POST /search` — Upload query image, select model, set number of results
- `GET/POST /upload_images` — Show image upload UI
- `POST /upload` — Upload images to a named folder for training
- `POST /train_model` — Train model on uploaded images (async)
- `GET /training_status` — Poll training progress
- `POST /train-model` — Train with force-retrain option
- `GET/POST /train_similar` — UI for selecting folder and model for training

**Workflow:**
1. Upload images to a named folder via `/upload`
2. Train the selected model via `/train_model` — feature vectors extracted per image are saved as `.npy` files in `static/feature/<model_name>/`
3. On `/search`, upload a query image; cosine similarity is computed against all stored feature vectors
4. Most similar images are returned ranked by descending similarity score

**Supported Models:**

| Model | Input Size | Output Features |
|---|---|---|
| EfficientNetB0 | 224×224 | Normalized L2 vector |
| ResNet50 | 224×224 | Normalized L2 vector |
| VGG19 | 224×224 | Normalized L2 vector |

---

### 2. Image Generation

**Route:** `GET/POST /generate`

Generate images from text prompts or transform existing images.

| Parameter | Type | Description |
|---|---|---|
| `prompt` | text | Description of the image to generate |
| `negative_prompt` | text | Elements to exclude |
| `model` | select | Prodia/Stable Diffusion model |
| `steps` | int | Diffusion steps (default: 20) |
| `sampling-method` | select | Sampler (e.g., Euler a) |
| `cfg-scale` | float | CFG scale (default: 7.0) |
| `width` / `height` | int | Output dimensions (default: 512×512) |
| `seed` | int | Seed (-1 for random) |
| `number-of-images` | int | Batch size |
| `input-image` | file | Optional — enables img2img mode |

If `input-image` is provided: calls `img2img()` via Prodia + OpenAI variations endpoint. Otherwise: calls `txt2img()` via Prodia + OpenAI generation endpoint.

---

### 3. Image Captioning

**Route:** `GET/POST /caption` *(requires login)*  
**Module:** `src/image_caption.py`

Uploads an image and generates an AI description using **Google Gemini 2.5 Flash**. The prompt instructs the model to describe the scene, landscape, art style, and any visible signs.

```python
generate_image_caption_ai(image_path: str) -> str
```

---

### 4. Visiting Card Data Extraction

**Routes:** `GET/POST /card`, `POST /upload_card`  
**Module:** `src/extractorcard.py`

**Pipeline:** EasyOCR reads text from the card → Groq LLM (`openai/gpt-oss-120b`) extracts structured JSON.

**Extracted Fields:** `first_name`, `last_name`, `designation`, `company_name`, `phone_numbers`, `email_address`, `website_url`, `street_address`, `city`, `state`, `pincode`, `country`

---

### 5. Image to Sketch Conversion

**Route:** `GET/POST /sketch`

Converts a color image to a pencil sketch using **OpenCV** — no external API needed.

**Pipeline:** Grayscale → CLAHE contrast → Laplacian edge sharpening → Invert + Gaussian blur → Dodge blend

Both original and sketch are returned as Base64 strings for in-browser display.

---

### 6. PDF Research Assistant

**Routes:** `GET /Research`, `POST /askbot`

Upload a PDF file and ask natural language questions. Extracted text is passed to **OpenAI GPT** to generate an answer.

---

### 7. AI Video Generation

**Route:** `GET /video-generation` *(requires login)*

**API Routes:**
- `POST /api/generate` — Start video generation for a topic
- `GET /api/status` — Poll generation status and logs
- `GET /video/<path>` — Serve the rendered MP4

See [Video Generation Pipeline](#video-generation-pipeline-yt_model) for full details.

---

## API Reference

| Method | Endpoint | Auth | Description |
|---|---|---|---|
| GET | `/` | ✅ | Dashboard home |
| GET/POST | `/login` | ❌ | User login |
| GET/POST | `/register` | ❌ | User registration |
| GET | `/logout` | ❌ | Clear session |
| GET/POST | `/caption` | ✅ | Image captioning |
| GET | `/video-generation` | ✅ | Video generation UI |
| POST | `/api/generate` | — | Start video generation job |
| GET | `/api/status` | — | Get generation state/logs |
| GET | `/video/<path>` | — | Stream rendered video |
| GET/POST | `/generate` | — | Image generation |
| GET/POST | `/search` | — | Visual similarity search |
| GET | `/Research` | — | PDF research UI |
| POST | `/askbot` | — | PDF Q&A endpoint |
| GET/POST | `/upload_images` | — | Image upload UI |
| POST | `/upload` | — | Upload images to folder |
| POST | `/train_model` | — | Start initial model training |
| GET | `/training_status` | — | Poll training status |
| POST | `/train-model` | — | Train with retrain option |
| GET | `/training-status` | — | Poll re-training status |
| GET/POST | `/train_similar` | — | Training configuration UI |
| GET/POST | `/card` | — | Visiting card UI |
| POST | `/upload_card` | — | Process visiting card image |
| GET/POST | `/sketch` | — | Sketch conversion |

---

## ML Models (Feature Extractors)

All three models (`model/`) wrap Keras pre-trained ImageNet models. Each exposes an `extract(img)` method that resizes to 224×224, runs inference, and returns an L2-normalized feature vector.

| Class | Keras Base | Feature Dim |
|---|---|---|
| `FeatureExtractor_EfficientNetB0` | `EfficientNetB0` | 1280 |
| `FeatureExtractor_ResNet50` | `ResNet50` | 2048 |
| `FeatureExtractor_VGG19` | `VGG19` | 512 |

The active model is selected via `model.txt` and loaded by `initialize_extractor(model_name)` in `app.py`.

---

## Video Generation Pipeline (`yt_model`)

Uses **PocketFlow** to orchestrate a multi-step LLM-driven workflow producing an animated educational video.

### Pipeline Flow

```
UserInputNode
  → InitialLLMNode      (Topic → Structured JSON video outline)
  → ScenePlannerNode    (Outline → Narrative scene plan + parse narrations)
  → VoiceOverNode       (Narrations → WAV audio via Resemble AI TTS)
  → ReviewNode          (Auto-approve in Web mode / interactive in CLI mode)
  → ManimCoderNode      (Scene plan → Manim Python code via LLM)
  → RenderNode          (Execute Manim → render MP4)
```

### Nodes

| Node | Role |
|---|---|
| `UserInputNode` | Reads topic from shared state or stdin |
| `InitialLLMNode` | Generates a structured JSON video outline via LLM |
| `ScenePlannerNode` | Converts outline to narrative scene plan; parses narration blocks |
| `VoiceOverNode` | Generates per-scene WAV files via Resemble AI TTS; caches by content hash |
| `ReviewNode` | Human-in-the-loop review; auto-approves in Web mode |
| `ManimCoderNode` | Generates + validates (AST, up to 5 LLM fix retries) Manim code; applies post-processing; syncs audio timing |
| `RenderNode` | Runs `manim` CLI on `generated_video.py` to render the final MP4 |

### Code Post-Processing (`fix_text_overflow`)

- Converts Unicode math symbols → LaTeX (`α` → `\alpha`, etc.)
- Adds `scale_to_fit_width()` to prevent text overflow
- Removes decorative/useless visuals (diagrams, flowcharts, neural network illustrations)
- Merges multiple `VideoScene` classes into one `construct()` method
- Normalises `ShowCreation` → `Create`

### Web vs CLI Mode

| Aspect | Web Mode | CLI Mode |
|---|---|---|
| Topic Input | HTTP POST `/api/generate` | `input()` prompt |
| Review Step | Auto-approved | Interactive menu |
| Status Updates | Polled via `/api/status` | `print()` to stdout |
| Video Output | Served via `/video/<path>` | Local file |

---

## Database Layer (`dbconfigs`)

| File | Purpose |
|---|---|
| `db_config.py` | `get_db_connection()`, `test_connection()`, `close_connection()` |
| `db_init.py` | Auto-creates `users` table on startup |
| `db_operations.py` | High-level CRUD with error handling and connection lifecycle management |

---

## Source Modules (`src`)

| Module | Key Function | Description |
|---|---|---|
| `image_caption.py` | `generate_image_caption_ai(path)` | Gemini 2.5 Flash image description |
| `extractorcard.py` | `extract_data_from_image(image)` | EasyOCR + Groq JSON extraction |
| `prodia_client.py` | `generate_image(prompt, ...)` | Prodia v2 text-to-image with retry logic |

---

## Running the Application

### Prerequisites
- Python 3.9+
- MySQL server running (`ai_tools_db` database)
- Manim installed (for video generation feature)
- All API keys set in `.env`

### Install & Run

```bash
pip install -r requirements.txt
python app.py
```

The app runs on `http://0.0.0.0:5000`.  
Logs → `flask_app.log` (rotating, max 10 MB × 10 files).

### First-Time Setup

1. Register at `http://localhost:5000/register`
2. Upload images via `/upload_images` → choose folder name + model
3. Train the model via the training UI
4. Use `/search` to query similar images

---

## File Storage Layout

| Path | Contents |
|---|---|
| `static/uploads/` | Temporary uploaded images |
| `static/UploadImages/<folder>/` | Per-folder training image datasets |
| `static/feature/<model>/` | `.npy` feature vectors per trained image |
| `static/featureimg/` | Mirror copies of training images for display |
| `audio/` | Per-scene voice-over WAV files + hash cache |
| `medias/videos/generated_video/` | Manim-rendered MP4 output |
| `generated_video.py` | Auto-generated Manim scene code (overwritten each run) |
| `debug_trace.txt` | Appended debug log for video generation |
| `llm_outputs.txt` | Archived LLM outputs and user feedback |
| `model.txt` | Active CNN model name |
| `feature.txt` | Sidebar feature names |

---

*Documented from source analysis of `app.py`, `src/`, `yt_model/`, `dbconfigs/`, and `model/`.*
