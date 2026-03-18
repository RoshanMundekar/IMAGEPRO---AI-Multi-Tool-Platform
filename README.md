# IMAGEPRO — AI Multi-Tool Platform

> A Flask-based web application that bundles multiple AI-powered image and video tools into a single platform. It supports image search, image generation, visiting card extraction, image captioning, sketch conversion, PDF research assistance, and AI video generation using Manim.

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
│   ├── Research.html           # PDF Q&A tool
│   └── Resume.html             # (Legacy — Resume parser, disabled)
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
| Resemble AI | Text-to-speech for video narrations | (configured in `utils.py`) |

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
    id          INT AUTO_INCREMENT PRIMARY KEY,
    username    VARCHAR(80)  NOT NULL UNIQUE,
    email       VARCHAR(120) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    created_at  DATETIME,
    last_login  DATETIME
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
- `GET /training-status` — Poll second training status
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

The selected model is stored in `model.txt` and loaded at runtime.

---

### 2. Image Generation

Generate images from text prompts or transform existing images.

**Route:** `GET/POST /generate`

**Inputs:**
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

**Behavior:**
- If `input-image` is provided: calls `img2img()` via Prodia + OpenAI variations endpoint
- Otherwise: calls `txt2img()` via Prodia + OpenAI generation endpoint
- Results rendered in `result.html`

---

### 3. Image Captioning

**Route:** `GET/POST /caption` *(requires login)*

**Module:** `src/image_caption.py`

Uploads an image and generates an AI description using **Google Gemini 2.5 Flash**. The prompt instructs the model to describe the scene, landscape, art style, and any visible signs.

**Key function:**
```python
generate_image_caption_ai(image_path: str) -> str
```

---

### 4. Visiting Card Data Extraction

**Routes:**
- `GET/POST /card` — Show card upload UI
- `POST /upload_card` — Process uploaded card image

**Module:** `src/extractorcard.py`

**Pipeline:**
1. **EasyOCR** reads all text from the visiting card image
2. Extracted text is passed to **Groq LLM** (`openai/gpt-oss-120b`) with a structured JSON extraction prompt
3. The LLM returns structured contact data as JSON

**Extracted Fields:**

| Field | Description |
|---|---|
| `first_name` / `last_name` | Cardholder name |
| `designation` | Job title |
| `company_name` | Organisation |
| `phone_numbers` | Phone number(s) |
| `email_address` | Email |
| `website_url` | Website |
| `street_address`, `city`, `state`, `pincode`, `country` | Address |

> **Note:** The Pillow `ANTIALIAS` attribute removed in Pillow 10+ is patched back for EasyOCR compatibility.

---

### 5. Image to Sketch Conversion

**Route:** `GET/POST /sketch`

Converts a color image to a high-quality pencil sketch using **OpenCV** — no external API needed.

**Processing pipeline:**
1. Convert to grayscale
2. Apply CLAHE contrast enhancement
3. Sharpen edges with Laplacian
4. Invert and Gaussian blur
5. Dodge blend to produce sketch

Both the original and sketch images are returned as Base64 strings for display.

---

### 6. PDF Research Assistant

**Route:** `GET /Research`, `POST /askbot`

Upload a PDF file and ask natural language questions. The PDF text is extracted and passed to **OpenAI GPT** to generate an answer.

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

All three models are defined in `model/` as wrappers around Keras pre-trained models with ImageNet weights.

### Common Pattern

```python
class FeatureExtractor_ModelName:
    def __init__(self):
        base_model = ModelClass(weights='imagenet', include_top=False, pooling='avg')
        self.model = Model(inputs=base_model.input, outputs=base_model.output)

    def extract(self, img: PIL.Image) -> np.ndarray:
        # Resize to 224x224, preprocess, predict
        # Returns L2-normalized feature vector
```

| Class | Keras Base | Feature Dim |
|---|---|---|
| `FeatureExtractor_EfficientNetB0` | `EfficientNetB0` | 1280 |
| `FeatureExtractor_ResNet50` | `ResNet50` | 2048 |
| `FeatureExtractor_VGG19` | `VGG19` | 512 |

The active model is selected at runtime based on `model.txt` and initialized via `initialize_extractor(model_name)` in `app.py`.

---

## Video Generation Pipeline (`yt_model`)

The video generation system uses **PocketFlow** — a lightweight agentic pipeline framework — to orchestrate a multi-step LLM-driven workflow that produces an animated educational video.

### Pipeline Flow

```
UserInputNode
    → InitialLLMNode       (Topic → Draft JSON outline)
    → ScenePlannerNode     (Draft → Narrative scene plan + parse narrations)
    → VoiceOverNode        (Narrations → WAV audio via Resemble AI TTS)
    → ReviewNode           (Auto-approve in Web mode, manual in CLI mode)
    → ManimCoderNode       (Scene plan → Manim Python code via LLM)
    → RenderNode           (Execute Manim → render MP4)
```

### Nodes (`yt_model/nodes.py`)

| Node | Role |
|---|---|
| `UserInputNode` | Reads topic from shared state or stdin |
| `InitialLLMNode` | Calls LLM with `INITIAL_PROMPT` to generate a structured JSON video outline |
| `ScenePlannerNode` | Converts the outline into a narrative scene plan using `SCENE_PLANNER_PROMPT`; parses narration blocks |
| `VoiceOverNode` | Generates per-scene WAV files using Resemble AI TTS; caches by content hash to avoid regeneration |
| `ReviewNode` | Displays plan for user approval; supports human-in-the-loop feedback loop; auto-approves in Web mode |
| `ManimCoderNode` | Generates Manim code via LLM with `MANIM_CODER_PROMPT`; includes AST syntax validation with up to 5 LLM fix retries; applies `fix_text_overflow()` post-processing; syncs audio with video timing |
| `RenderNode` | Runs `manim` CLI on `generated_video.py` to render the final MP4 |

### Code Post-Processing (`fix_text_overflow`)

Applied after LLM code generation to fix common Manim code issues:
- Converts Unicode math symbols (α, β, π…) to LaTeX commands (`\alpha`, `\beta`, `\pi`…)
- Fixes text overflow by adding `scale_to_fit_width()` to titles, key points, and MathTex elements
- Removes decorative visual elements (diagrams, neural network visualisations, flowcharts)
- Ensures a single `VideoScene(Scene)` class by merging multiple scene classes
- Fixes VGroup self-reference bugs
- Normalises deprecated `ShowCreation` → `Create`

### Audio Synchronisation (`sync_audio_with_video`)

Adjusts Manim `self.wait()` durations before `FadeOut` calls so that scene visuals match the voice-over audio length.

### Web Mode vs CLI Mode

| Aspect | Web Mode | CLI Mode |
|---|---|---|
| Topic Input | HTTP POST `/api/generate` | `input()` prompt |
| Review Step | Auto-approved | Interactive menu |
| Status Updates | Via `generation_state` dict (polled by `/api/status`) | `print()` to stdout |
| Video Output | Served via `/video/<path>` | Local file |

### Shared State Keys

| Key | Type | Description |
|---|---|---|
| `user_query` | str | Topic for the video |
| `draft_output` | dict | JSON outline from InitialLLMNode |
| `scene_plan` | str | Narrative scene plan text |
| `narrations` | list[str] | Parsed narration strings |
| `voice_over_files` | list[str] | Paths to generated WAV files |
| `manim_code` | str | Final Manim Python code |
| `output_file` | str | `generated_video.py` |
| `on_progress` | callable | Progress callback for Web UI |
| `auto_approve` | bool | Skip interactive review |

---

## Database Layer (`dbconfigs`)

### `db_config.py`
Manages MySQL connection using PyMySQL. Returns `DictCursor` so all results are Python dicts.

```python
get_db_connection() → pymysql.Connection
test_connection()   → bool
close_connection(connection)
```

### `db_init.py`
Auto-creates the `users` table if it doesn't already exist. Called once at application startup.

### `db_operations.py`
High-level CRUD functions wrapping raw SQL queries with proper error handling and connection lifecycle management.

---

## Source Modules (`src`)

### `src/image_caption.py`

```python
generate_image_caption_ai(image_path: str) -> str
```
- Loads image with Pillow
- Sends image + prompt to **Gemini 2.5 Flash** via `google-generativeai`
- Returns descriptive caption text

### `src/extractorcard.py`

```python
extract_data_from_image(image) -> dict
```
Internal helpers:
- `load_ocr_model()` — Initialises EasyOCR reader (English)
- `extract_text_from_image(image)` — Runs OCR, returns joined text string
- `generate_prompt(text)` → str — Builds JSON extraction prompt
- `extract_information_with_groq(image_text)` → dict — Calls Groq LLM

### `src/prodia_client.py`

```python
generate_image(
    prompt, width=1024, height=1024, steps=4,
    job_type="inference.flux-fast.schnell.txt2img.v2",
    output_path="output.jpg"
) -> str | None
```
- Constructs a Prodia v2 job payload
- Uses a `requests.Session` with automatic retry logic
- Saves response JPEG to `output_path`, returns path on success

---

## Running the Application

### Prerequisites
- Python 3.9+
- MySQL server running (database `ai_tools_db`)
- Manim installed (for video generation)
- All API keys set in `.env`

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Start the Server

```bash
python app.py
```

The app runs on `http://0.0.0.0:5000`.

Logs are written to `flask_app.log` (rotating, max 10 MB × 10 files). Errors also appear on the console.

### First-Time Setup

1. Register a new user at `http://localhost:5000/register`
2. Upload images via `/upload_images` → select a folder name and model
3. Train the model via the training UI
4. Use `/search` to query similar images

---

## File Storage Layout

| Path | Contents |
|---|---|
| `static/uploads/` | Temporarily stored uploaded images (captioning, etc.) |
| `static/UploadImages/<folder>/` | Per-folder training image datasets |
| `static/feature/<model>/` | `.npy` feature vectors for each trained image |
| `static/featureimg/` | Mirror copies of training images (for search result display) |
| `audio/` | Per-scene voice-over WAV files + content-hash cache files |
| `medias/videos/generated_video/` | Manim-rendered MP4 output |
| `generated_video.py` | Auto-generated Manim scene code (overwritten each run) |
| `debug_trace.txt` | Appended debug/trace log for video generation runs |
| `llm_outputs.txt` | Archived LLM outputs and user feedback from video generation |
| `model.txt` | Stores the current active CNN model name |
| `feature.txt` | Stores sidebar feature names visible to users |

---

*Documentation generated from source code analysis of `app.py`, `src/`, `yt_model/`, `dbconfigs/`, and `model/`.*
