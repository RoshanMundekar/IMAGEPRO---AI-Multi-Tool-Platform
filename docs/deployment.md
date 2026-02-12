# Deployment Documentation

This guide outlines the steps required to deploy and run the AI Multi-Tool Suite in local and production environments.

## Prerequisites

- **Python**: v3.9 or higher
- **GPU (Optional but recommended)**: For training large datasets (CPU works but is slower).
- **API Keys**:
  - `OPENAI_API_KEY`: Required for Resume Summary and OpenAI Image Generation.
  - `PRODIA_API_KEY`: Required for Stable Diffusion Image Generation.

## Deployment Flow

### 1. Environment Setup
Clone the repository and initialize a virtual environment:
```powershell
python -m venv venv
.\venv\Scripts\activate
```

### 2. Dependency Installation
Install core libraries and neural network frameworks:
```powershell
pip install -r requirements.txt
```
*Note: Ensure `tensorflow` or `torch` is installed based on your preferred extractor logic.*

### 3. Configuration
Configure the `.env` file in the root directory:
```env
OPENAI_API_KEY=your_key_here
PRODIA_API_KEY=your_key_here
UPLOAD_FOLDER=./static/uploads
```

### 4. Initialization
Ensure the directory structure exists for feature storage:
```powershell
mkdir -p static/feature/vgg19
mkdir -p static/feature/efficientnetb0
mkdir -p static/featureimg
```

### 5. Launching the Application
Run the Flask server:
```powershell
python app.py
```
Default URL: `http://127.0.0.1:5000`

## Production Considerations

- **WSGI Server**: Use `gunicorn` or `waitress` instead of the Flask dev server.
- **Reverse Proxy**: Place the application behind `NGINX` or `Apache` for SSL and load balancing.
- **Resource Limits**: Image processing and neural inference are memory intensive. Monitor RAM usage during bulk ingestion.
- **Static Assets**: In production, serve the `static/` folder directly via your web server for better performance.

## Troubleshooting
- **ModuleNotFoundError**: Ensure the `venv` is active and `pip install` succeeded.
- **API Timeout**: Check network connectivity to OpenAI/Prodia APIs.
- **CUDA Errors**: If using a GPU, ensure matching versions of CUDA Toolkit and CuDNN are installed.
