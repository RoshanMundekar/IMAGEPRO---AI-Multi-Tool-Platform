#=============================================================================================================
                                        # ALL IMPORT HERE
#=============================================================================================================
from src.image_caption import generate_image_caption_ai
import random
import numpy as np
import os
import openai
from flask import request, Flask, render_template,abort,flash,redirect,jsonify,url_for,session,send_from_directory
from PIL import Image
from datetime import datetime 
from dotenv import load_dotenv
from io import BytesIO
import base64
import json
from pathlib import Path
from werkzeug.utils import secure_filename
import os
import time
from pathlib import Path
from threading import Thread
from sklearn.metrics.pairwise import cosine_similarity
from model.EfficientNetB0 import FeatureExtractor_EfficientNetB0
from model.ResNet50 import FeatureExtractor_ResNet50
from model.VGG19 import FeatureExtractor_VGG19
import cv2
from PIL import Image
from src.extractorcard import extract_data_from_image
import logging
from logging.handlers import RotatingFileHandler
from werkzeug.security import generate_password_hash, check_password_hash
from functools import wraps
import sys
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from dbconfigs import db_operations
from dbconfigs.db_init import initialize_database

#=============================================================================================================
load_dotenv()
#=============================================================================================================
                                        # CREATE APP CONSTRUCTOR HERE
#=============================================================================================================
# Initialize Flask app
app = Flask(__name__)




# Set the logger level
app.logger.setLevel(logging.DEBUG)  # Set to DEBUG to capture all log levels

# Create a rotating file handler
file_handler = RotatingFileHandler('flask_app.log', maxBytes=10240, backupCount=10)
file_handler.setLevel(logging.INFO)  # This will log INFO, WARNING, ERROR, and CRITICAL levels

# Create a custom format for the logs
formatter = logging.Formatter('%(asctime)s %(levelname)s %(name)s: %(message)s')
file_handler.setFormatter(formatter)

# Add the handler to the app's logger
app.logger.addHandler(file_handler)

# Optional: Add a console handler to see errors in the console as well
console_handler = logging.StreamHandler()
console_handler.setLevel(logging.ERROR)  # Log only errors to the console
console_handler.setFormatter(formatter)
app.logger.addHandler(console_handler)




app.config['MAX_CONTENT_LENGTH'] = 500 * 1024 * 1024  
app.secret_key = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')
app.config['SESSION_TYPE'] = 'filesystem'
app.config['PERMANENT_SESSION_LIFETIME'] = 86400  # 24 hours

# Initialize database automatically on startup
print("="*80)
print("Initializing database...")
if initialize_database():
    print("[SUCCESS] Database initialized successfully!")
else:
    print("[FAILED] Database initialization failed. Please check your MySQL connection and credentials.")
print("="*80)
#=============================================================================================================
                                        # Define upload and feature folders
#=============================================================================================================
UPLOAD_FOLDER = './static/uploads/' 
UPLOAD_FOLDER_BASE = './static/UploadImages/'
FEATURE_FOLDER_BASE = "./static/feature"
FEATUREIMG_FOLDER_BASE = "./static/featureimg"

# Create folders if they don't exist
folders = [
    UPLOAD_FOLDER,
    UPLOAD_FOLDER_BASE,
    FEATURE_FOLDER_BASE,
    FEATUREIMG_FOLDER_BASE
]

for folder in folders:
    os.makedirs(folder, exist_ok=True)


training_status = {"status": "idle", "progress": 0}
features, img_paths = [], []  # Track extracted features and their image paths globally


FEATURE_FOLDER_BASE = ''
def feature_path_initialiser(feature_folder):
    global FEATURE_FOLDER_BASE
    FEATURE_FOLDER_BASE = './static/feature/'+feature_folder.lower()
    if not os.path.exists(FEATURE_FOLDER_BASE):
        os.makedirs(FEATURE_FOLDER_BASE)

if not os.path.exists(UPLOAD_FOLDER_BASE):
    os.makedirs(UPLOAD_FOLDER_BASE)
#=============================================================================================================

# Initialize Prodia API client with the API key
# prodia_client = Prodia(api_key=os.getenv('PRODIA_API_KEY'))
# model_names = prodia_client.list_models()

# Function to read the selected model from model.txt and set 'fe' globally
def get_selected_model():
    if not os.path.exists('model.txt'):
        return 'EfficientNetB0'  # Default model
    with open('model.txt', 'r') as file:
        return file.read().strip()
    
#=============================================================================================================
                                        # Initialize the Feature Extractor based on model selection
#=============================================================================================================   
fe = None
def initialize_extractor(selected_model):
    global fe
    if selected_model == 'EfficientNetB0':
        fe = FeatureExtractor_EfficientNetB0()
    elif selected_model == 'ResNet50':
        fe = FeatureExtractor_ResNet50()
    elif selected_model == 'VGG19':
        fe = FeatureExtractor_VGG19()

def get_folder_names(path):
    folder_names = [name for name in os.listdir(path) if os.path.isdir(os.path.join(path, name))]
    return folder_names

def feature_initializer(FEATURE_FOLDER_BASE):
    global features
    global img_paths
    img_feature = []
    for feature_path in Path(FEATURE_FOLDER_BASE).glob("*.npy"):  # Loop through all saved features
        img_feature.append(np.load(feature_path))  # Load feature vector from .npy file
        img_paths.append(Path("./static/featureimg") / (feature_path.stem + ".jpg"))  # Create path for the corresponding image
    features = np.array(img_feature)  # Convert feature list to a NumPy array for vectorized operations
feature_initializer(FEATURE_FOLDER_BASE)


# Convert image to base64 string
def image_to_base64_str(image):
    buffer = BytesIO()
    image.save(buffer, format='PNG')
    buffer.seek(0)
    return base64.b64encode(buffer.read()).decode('utf-8')
#=============================================================================================================
                                    # Generate image from text prompt using Prodia API
#============================================================================================================= 

def txt2img(prompt, negative_prompt, model, steps, sampler, cfg_scale, width, height, seed):
    params = {
        "prompt": prompt,
        "negative_prompt": negative_prompt,
        "model": model,
        "steps": steps,
        "sampler": sampler,
        "cfg_scale": cfg_scale,
        "width": width,
        "height": height,
        "seed": seed
    }
    
    validate_params(params)
    
    print("Sending request with parameters:", json.dumps(params, indent=4))
    result = prodia_client.generate(params)
    job = prodia_client.wait(result)
    
    return job["imageUrl"]


def img2img(input_image, denoising, prompt, negative_prompt, model, steps, sampler, cfg_scale, width, height, seed):
    params = {
        "imageData": image_to_base64(input_image),
        "denoising_strength": denoising,
        "prompt": prompt,
        "negative_prompt": negative_prompt,
        "model": model,
        "steps": steps,
        "sampler": sampler,
        "cfg_scale": cfg_scale,
        "width": width,
        "height": height,
        "seed": seed
    }
    
    validate_params(params)
    
    print("Sending request with parameters:", json.dumps(params, indent=4))
    result = prodia_client.transform(params)
    job = prodia_client.wait(result)
    
    return job["imageUrl"]


def process_image(input_image):
    img = Image.open(input_image)
    img = img.convert("RGBA")
    output_io = BytesIO()
    img.save(output_io, format='PNG', optimize=True, quality=85)
    if output_io.tell() > 4 * 1024 * 1024:
        raise ValueError("Compressed image is still larger than 4 MB")
    output_io.seek(0)
    return output_io


#=============================================================================================================
                                    # If feature.txt doesn't exist, return an empty list
#============================================================================================================= 

def get_features():
    if not os.path.exists('feature.txt'):
        return []
    with open('feature.txt', 'r') as file:
        features = [line.strip() for line in file.readlines() if line.strip()]
    if not features:
        return []
    return features


def get_models():
    if not os.path.exists('model.txt'):
        return []
    with open('model.txt','r') as file:
        models = [line.strip() for line in file.readlines() if line.strip()]
    if not models:
        return []
    return models

#=============================================================================================================
                                    # AUTHENTICATION DECORATOR AND ROUTES
#============================================================================================================= 

def login_required(f):
    """
    Decorator to protect routes that require authentication
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            flash('Please login to access this page.', 'error')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

@app.route('/login', methods=['GET', 'POST'])
def login():
    """
    Handle user login
    """
    # If already logged in, redirect to dashboard
    if 'user_id' in session:
        return redirect(url_for('index'))
    
    if request.method == 'POST':
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '')
        
        # Validate input
        if not email or not password:
            flash('Please provide both email and password.', 'error')
            return render_template('login.html')
        
        # Check if user exists
        user = db_operations.get_user_by_email(email)
        
        if user and check_password_hash(user['password_hash'], password):
            # Login successful
            session['user_id'] = user['id']
            session['username'] = user['username']
            session['email'] = user['email']
            session.permanent = True
            
            # Update last login
            db_operations.update_last_login(user['id'])
            
            flash('Login successful! Welcome back.', 'success')
            return redirect(url_for('index'))
        else:
            flash('Invalid email or password. Please try again.', 'error')
            return render_template('login.html')
    
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    """
    Handle user registration
    """
    # If already logged in, redirect to dashboard
    if 'user_id' in session:
        return redirect(url_for('index'))
    
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '')
        confirm_password = request.form.get('confirm_password', '')
        
        # Validate input
        if not username or not email or not password:
            flash('All fields are required.', 'error')
            return render_template('register.html')
        
        if len(username) < 3:
            flash('Username must be at least 3 characters long.', 'error')
            return render_template('register.html')
        
        if len(password) < 6:
            flash('Password must be at least 6 characters long.', 'error')
            return render_template('register.html')
        
        if password != confirm_password:
            flash('Passwords do not match.', 'error')
            return render_template('register.html')
        
        # Check if email already exists
        if db_operations.check_email_exists(email):
            flash('Email already registered. Please login instead.', 'error')
            return render_template('register.html')
        
        # Check if username already exists
        if db_operations.check_username_exists(username):
            flash('Username already taken. Please choose another.', 'error')
            return render_template('register.html')
        
        # Create user
        password_hash = generate_password_hash(password)
        user_id = db_operations.create_user(username, email, password_hash)
        
        if user_id:
            # Auto-login after registration
            session['user_id'] = user_id
            session['username'] = username
            session['email'] = email
            session.permanent = True
            
            flash('Registration successful! Welcome to IMAGEPRO.', 'success')
            return redirect(url_for('index'))
        else:
            flash('Registration failed. Please try again.', 'error')
            return render_template('register.html')
    
    return render_template('register.html')

@app.route('/logout')
def logout():
    """
    Handle user logout
    """
    session.clear()
    flash('You have been logged out successfully.', 'success')
    return redirect(url_for('login'))

#=============================================================================================================
                                    # IMAGE CAPTION FEATURE
#============================================================================================================= 

@app.route('/caption', methods=['GET', 'POST'])
@login_required
def image_caption():
    """
    Handle image caption generation
    """
    if request.method == 'POST':
        if 'image' not in request.files:
            flash('No image file uploaded.', 'error')
            return redirect(url_for('image_caption'))
        
        file = request.files['image']
        
        if file.filename == '':
            flash('No selected file.', 'error')
            return redirect(url_for('image_caption'))
        
        if file:
            try:
                # Save uploaded image
                filename = secure_filename(file.filename)
                timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
                filename = f"{timestamp}_{filename}"
                filepath = os.path.join(UPLOAD_FOLDER, filename)
                file.save(filepath)
                
                # Generate caption (placeholder - replace with actual AI API)
                caption = generate_image_caption_ai(filepath)
                
                # Get URL for displaying image
                image_url = f"/static/uploads/{filename}"
                
                return render_template('image_caption.html', 
                                     caption=caption, 
                                     image_url=image_url)
                                     
            except Exception as e:
                app.logger.error(f"Error processing image: {e}")
                flash('Error processing image. Please try again.', 'error')
                return redirect(url_for('image_caption'))
    
    return render_template('image_caption.html')

#=============================================================================================================


#=============================================================================================================
                                    # VIDEO GENERATION FEATURE
#============================================================================================================= 


from yt_model.flow import build_flow
import threading

generation_state = {
    "is_running": False,
    "status": "idle",
    "logs": [],
    "current_step_index": 0,
    "video_url": None,
    "metadata": {}
}


@app.route('/video-generation', methods=['GET'])
@login_required
def video_generation():
    return render_template('video_generation.html')


@app.route('/api/generate', methods=['POST'])
# @login_required
def generate_video_api():
    data = request.json
    topic = data.get('topic')
    
    if not topic:
        return jsonify({"error": "No topic provided"}), 400
        
    if generation_state["is_running"]:
        return jsonify({"error": "A generation is already in progress"}), 429
        
    # Reset state
    generation_state["is_running"] = True
    generation_state["status"] = "running"
    generation_state["logs"] = []
    generation_state["current_step_index"] = 0
    generation_state["video_url"] = None
    generation_state["metadata"] = data
    
    # Cleanup old videos to avoid false positives
    import shutil
    old_video_dir = os.path.join("medias", "videos", "generated_video")
    if os.path.exists(old_video_dir):
        try:
             shutil.rmtree(old_video_dir)
             print(f"Cleaned up old video directory: {old_video_dir}")
        except Exception as e:
             print(f"Warning: Could not clean up old videos: {e}")

    # Start thread
    thread = threading.Thread(target=run_agent_flow, args=(topic,))
    thread.start()
    
    return jsonify({"message": "Generation started", "topic": topic})

@app.route('/api/status', methods=['GET'])
def status():
    return jsonify(generation_state)

@app.route('/video/<path:filename>')
def serve_video(filename):
    return send_from_directory('medias/videos/generated_video', filename)

import sys

class LoggerWriter:
    def __init__(self, log_list):
        self.log_list = log_list

    def write(self, message):
        if message.strip() != "":
            self.log_list.append(message.strip())

    def flush(self):
        pass

def run_agent_flow(topic):
    original_stdout = sys.stdout
    try:
        # Capture stdout
        sys.stdout = LoggerWriter(generation_state["logs"])
        
        generation_state["logs"].append(f"Starting flow for topic: {topic}")
        
        # Progress callback to update global state
        def on_progress(step_name, step_index):
            generation_state["current_step_index"] = step_index
            msg = f"STEP UPDATE: {step_name}"
            generation_state["logs"].append(msg)
            # Find a way to log to file too
            try:
                with open("debug_trace.txt", "a", encoding="utf-8") as f:
                     f.write(f"{datetime.now().strftime('%H:%M:%S')} - {msg}\n")
            except:
                pass
            
        shared = {
            "user_query": topic,
            "on_progress": on_progress,
            "auto_approve": True # Enable non-blocking mode for Web UI
        } 
        
        # Initialize debug log
        with open("debug_trace.txt", "a", encoding="utf-8") as f:
            f.write(f"\n{'='*50}\nNEW RUN: {topic}\n{'='*50}\n") 
        
        # Build flow
        flow = build_flow()
        flow.run(shared)
        
        generation_state["status"] = "completed"
        generation_state["current_step_index"] = 5
        
        # Find the generated video file recursively in medias/videos
        # Manim output structure varies by quality setting (-ql=480p15, -qm=720p30, etc)
        video_base_dir = os.path.join("medias", "videos", "generated_video")
        video_url = None
        
        if os.path.exists(video_base_dir):
            for root, dirs, files in os.walk(video_base_dir):
                if "partial_movie_files" in root:
                    continue
                for f in files:
                    if f.endswith(".mp4"):
                         # Found a video!
                         full_path = os.path.join(root, f)
                         # Assuming the latest one is what we want if multiple exist
                         relative_path = os.path.relpath(full_path, "medias/videos/generated_video")
                         video_url = f"/video/{relative_path.replace(os.path.sep, '/')}"
                         break
                if video_url:
                    break
        
        if video_url:
            generation_state["video_url"] = video_url
            generation_state["logs"].append(f"Video ready at: {video_url}")
        else:
             generation_state["logs"].append("No video file found in output directory.")
        
    except Exception as e:
        generation_state["status"] = "error"
        generation_state["error"] = str(e)
        import traceback
        error_msg = f"ERROR: {str(e)}"
        generation_state["logs"].append(error_msg)
        traceback.print_exc()
        
        # Log to file
        try:
            with open("debug_trace.txt", "a", encoding="utf-8") as f:
                f.write(f"\n{error_msg}\n")
                traceback.print_exc(file=f)
        except:
            pass
        
    finally:
        if generation_state.get("status") != "error":
            generation_state["status"] = "completed"
        generation_state["is_running"] = False
        sys.stdout = original_stdout



#=============================================================================================================
                                    # ROUTER START HERE MAIN PAGE
#============================================================================================================= 

@app.route('/')
@login_required
def index():
   
    features = get_features()
    if not features:
        message = "No features are available to be used"
    else:
        message = None
    return render_template('index.html', features=features, message=message)

#=============================================================================================================
                                    # IMAGE GENERATE FEATURE
#============================================================================================================= 
@app.route('/generate', methods=['POST', 'GET'])
def generate_images():
    features = get_features()
    if not features:
        message = "No features are available to be used"
    else:
        message = None

    # Load model names and samplers from Prodia
    try:
        model_names = prodia_client.list_models()
        sampling_method = prodia_client.list_samplers()
    except Exception:
        model_names = []
        sampling_method = []

    if request.method == 'POST':
        try:
            model = request.form['model']
            prompt = request.form['prompt']
            negative_prompt = request.form.get('negative-prompt', '')
            steps = request.form.get('steps', 20)
            sampling_method_val = request.form.get('sampling-method', 'Euler a')
            cfg_scale = request.form.get('cfg-scale', 7.0)
            width = request.form.get('width', 512)
            height = request.form.get('height', 512)
            seed = request.form.get('seed', -1)
            number_of_images = int(request.form.get('number-of-images', 1))
            input_image = request.files.get('input-image', None)
            
            generated_images = []
            image_urls = []

            if input_image and input_image.filename != '':
                input_image_obj = Image.open(input_image.stream).convert("RGBA")
                for i in range(number_of_images):
                    current_seed = int(seed) if int(seed) != -1 else random.randint(0, 1000000000)
                    if i > 0: current_seed += i * 7
                    
                    result = img2img(
                        input_image=input_image_obj,
                        denoising=float(request.form.get('denoising-strength', 0.6)),
                        prompt=prompt,
                        negative_prompt=negative_prompt,
                        model=model,
                        steps=int(steps),
                        sampler=sampling_method_val,
                        cfg_scale=float(cfg_scale),
                        height=int(height),
                        width=int(width),
                        seed=current_seed
                    )
                    generated_images.append(result)

                # OpenAI Variations
                openai_n = min(number_of_images, 5)
                try:
                    input_image.seek(0)
                    response = openai.Image.create_variation(
                        image=input_image.stream,
                        n=openai_n,
                        size="1024x1024"
                    )
                    image_urls = [image['url'] for image in response['data']]
                except Exception as e:
                    print(f"OpenAI Error: {e}")

            else:
                for i in range(number_of_images):
                    current_seed = int(seed) if int(seed) != -1 else random.randint(0, 1000000000)
                    if i > 0: current_seed += i * 7
                    
                    result = txt2img(
                        prompt=prompt,
                        negative_prompt=negative_prompt,
                        model=model,
                        steps=int(steps),
                        sampler=sampling_method_val,
                        cfg_scale=float(cfg_scale),
                        height=int(height),
                        width=int(width),
                        seed=current_seed
                    )
                    generated_images.append(result)

                # OpenAI Generations
                openai_n = min(number_of_images, 5)
                try:
                    response = openai.Image.create(
                        prompt=prompt,
                        n=openai_n,
                        size="1024x1024"
                    )
                    image_urls = [image['url'] for image in response['data']]
                except Exception as e:
                    print(f"OpenAI Error: {e}")

            return render_template('result.html', generated_images=generated_images, image_urls=image_urls, features=features, message=message)
        except Exception as e:
            return f"An error occurred: {str(e)}", 500
    else:
        return render_template('generate.html', sampling_method=sampling_method, model_names=model_names, features=features, message=message)


#=============================================================================================================
                                    # IMAGE SEARCH FEATURE
#============================================================================================================= 


@app.route('/search', methods=['GET', 'POST'])
def search_image():
    features2 = get_features()
    models = get_models()
    message = None
    
    if not features2:
        message = "No features are available to be used"
    
    if request.method == 'POST': 
        file = request.files.get('query_img')
        if not file:
            flash("No image file uploaded. Please upload an image.", 'error')
            return redirect(url_for('search_image'))
        
        # Attempt to open the image file
        try:
            img = Image.open(file.stream)
        except Exception as e:
            flash("Error loading image. Please try a different file.", 'error')
            return redirect(url_for('search_image'))
        
        # Get and validate the number of images to display
        try:
            num_of_images = int(request.form.get('slider', 2))
        except ValueError:
            flash("Invalid number of images selected. Please enter a valid number.", 'error')
            return redirect(url_for('search_image'))
        
        # Get and validate the selected model name
        model_name = request.form.get('modelName')
        if not model_name:
            flash("Please select a model.", 'error')
            return redirect(url_for('search_image'))
        
        # Set up the feature folder path
        FEATURE_FOLDER_BASE = f'./static/feature/{model_name.lower()}'
        
        # Check if the feature folder exists
        if not os.path.exists(FEATURE_FOLDER_BASE):
            flash(f"The feature folder for model '{model_name}' does not exist. Please train the model first.", 'error')
            return redirect(url_for('search_image'))
        else:
            # Proceed if the folder exists
            feature_path_initialiser(model_name)
            feature_initializer(FEATURE_FOLDER_BASE=FEATURE_FOLDER_BASE)
            initialize_extractor(model_name)
            
            global fe
            query = fe.extract(img)
            cos_sim = cosine_similarity([query], features)[0]
            ids = np.argsort(-cos_sim)[1:num_of_images+1]
            scores = [(cos_sim[id], img_paths[id]) for id in ids]
            
            return render_template(
                'search.html', 
                query_path=image_to_base64_str(img), 
                scores=scores, 
                features=features2, 
                models=models, 
                model_name=model_name, 
                num_of_images=num_of_images
            )
    
    # Render the default homepage on GET request
    return render_template(
        'search.html', 
        query_path=None, 
        scores=None, 
        features=features2, 
        message=message, 
        models=models, 
        model_name=None, 
        num_of_images=2
    )
        
#=============================================================================================================
                                    # RESUME EXTRACTION
#============================================================================================================= 

# def _read_file_from_path(path):
#     reader = PdfReader(path) 
#     data = ""
#     for page_no in range(len(reader.pages)):
#         page = reader.pages[page_no] 
#         data += page.extract_text()
#     return data 


# @app.route('/resume', methods=['GET', 'POST'])
# def resume():
#     features = get_features()
#     if not features:
#         message2 = "No features are available to be used"
#     else:
#         message2 = None
#     if request.method == 'POST':
#         if 'query_pdf' not in request.files:
#             return render_template('Resume.html', error="No file part")
#         new_file = request.files['query_pdf'] 
#         print(new_file)
#         if new_file.filename == '':
#             return render_template('Resume.html', error="No selected file")
#         if new_file and new_file.filename.endswith('.pdf'):
#             pdf_path = os.path.join(UPLOAD_FOLDER, new_file.filename)
#             new_file.save(pdf_path) 
#             print(pdf_path)
#             data = _read_file_from_path(pdf_path)
#             extracted_data = ats_extractor(data)
#             data=json.loads(extracted_data)
#             print(data)
#             return render_template('Resume.html', message="File uploaded successfully!", data=data,features=features)
#         else:
#             return render_template('Resume.html', error="Please upload a valid PDF file",features=features)
#     return render_template('Resume.html',features=features,message2=message2) 


#=============================================================================================================
                                    # RESUME EXTRACTION AND ASK QUESTIONS
#============================================================================================================= 


@app.route('/Research')
def Research():
    features = get_features()
    if not features:
        message = "No features are available to be used"
    else:
        message = None
    return render_template('Research.html',features=features,message=message)


@app.route('/askbot', methods=['POST'])
def askbot():
    features = get_features()
    if request.method == 'POST':
        uploaded_file = request.files.get('resume')
        search_phrase = request.form.get('question')
        if uploaded_file and uploaded_file.filename.endswith('.pdf'):
            filename = secure_filename(uploaded_file.filename)
            file_path = os.path.join(UPLOAD_FOLDER, uploaded_file.filename)
            uploaded_file.save(file_path)
            extracted_text = extract_text_from_pdf(file_path)
            if extracted_text:
                answer = get_openai_answer(extracted_text, search_phrase)
                print(search_phrase)
                print(answer)
                return render_template('Research.html', question=search_phrase, answer=answer,features=features)
            else:
                return "Could not extract text from the PDF.", 400
        else:
            return "Invalid file type. Please upload a PDF.", 400
    return render_template('Research.html',features=features)

#=============================================================================================================
                                # UPLOAD IMAGE IN FOLDER FOR IMAGE SEARCH APP
#============================================================================================================= 

@app.route('/upload_images', methods=['GET', 'POST'])
def upload_images():
    features = get_features()
    models = get_models()
    message1 = None if features else "No features are available to be used"
    return render_template('upload.html', features=features, message1=message1,models=models)

@app.route('/upload', methods=['POST'])
def upload_im():
    try:
        folder_name = request.form.get('folder_name')
        files = request.files.getlist('images[]')
        
        global fe
        model_name = request.form.get('modelName')  
        feature_path_initialiser(model_name)
        initialize_extractor(model_name)
        feature_path_initialiser(model_name)
        
        if not folder_name:
            return jsonify({'error': 'Folder name is required!'}), 400

        folder_path = os.path.join(UPLOAD_FOLDER_BASE, folder_name)
        if not os.path.exists(folder_path):
            os.makedirs(folder_path)
        
        for file in files:
            if file and file.filename:
                file_path = os.path.join(folder_path, file.filename)
                file.save(file_path)
                file.seek(0) 
                file_content = BytesIO(file.read()) 
                file_path1 = os.path.join("./static/featureimg/", file.filename) 
                with open(file_path1, 'wb') as f:
                    f.write(file_content.getvalue())
    
        return jsonify({'message': 'Images uploaded successfully!'}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

def model_training_task(folder_name):
    global training_status
    training_status['status'] = 'in-progress'
    training_status['progress'] = 0

    folder_path = os.path.join(UPLOAD_FOLDER_BASE, folder_name)
    image_paths = sorted(Path(folder_path).glob("*.jpg"))
    total_images = len(image_paths)
    
    if total_images == 0:
        training_status['status'] = 'completed'
        training_status['progress'] = 100
        return

    for idx, img_path in enumerate(image_paths, start=1):
        print(f"Processing image: {img_path}")
        feature = fe.extract(img=Image.open(img_path))
        feature_path = Path(FEATURE_FOLDER_BASE) / (img_path.stem + ".npy")
        np.save(feature_path, feature)
        
        # Calculate progress
        progress_percentage = (idx / total_images) * 100
        training_status['progress'] = progress_percentage
        print(f"Progress: {progress_percentage:.2f}%")
    
    training_status['status'] = 'completed'
    training_status['progress'] = 100
    print(f"Training completed on folder: {folder_name}")

@app.route('/train_model', methods=['POST'])
def train_model():
    data = request.get_json()
    folder_name = data.get('folder_name')
    if not folder_name:
        return jsonify({'error': 'Folder name is required!'}), 400
    folder_path = os.path.join(UPLOAD_FOLDER_BASE, folder_name)
    if not os.path.exists(folder_path):
        return jsonify({'error': 'Folder does not exist!'}), 400
    thread = Thread(target=model_training_task, args=(folder_name,))
    thread.start()
    return jsonify({'message': 'Model training started.'}), 200

@app.route('/training_status', methods=['GET'])
def training_status_endpoint():
    global training_status
    return jsonify(training_status)
#=============================================================================================================
                                # TRAIN SIMILAR IMAGE FOLDER SEARCH APP
#============================================================================================================= 
training_status1 = {'status': 'in-progress', 'progress': 0}
features = []
img_paths = []
@app.route('/train_similar', methods=['GET', 'POST'])
def train_similar():
    features = get_features()
    models = get_models()
    if not features:
        message1 = "No features are available to be used"
    else:
        message1 = None
    folder_names = get_folder_names('./static/UploadImages')
    return render_template('train_similar.html',features=features,message1=message1,folder_names=folder_names,models=models)

def model_training_task1(folder_name, force_retraining):
    global training_status1, features, img_paths
    training_status1['status'] = 'in-progress'
    training_status1['progress'] = 0
    
    folder_path = os.path.join(UPLOAD_FOLDER_BASE, folder_name)
    img_paths_in_folder = list(Path(folder_path).glob("*.jpg"))
    total_images = len(img_paths_in_folder)
    trained_images_count = 0
    
    for idx, img_path in enumerate(sorted(img_paths_in_folder), start=1):
        feature_path = Path(FEATURE_FOLDER_BASE) / (img_path.stem + ".npy")
        
        # Check if we should skip or retrain
        if feature_path.exists() and not force_retraining:
            print(f"Skipping {img_path.name} (feature already exists)")
            continue  # Skip if force_retraining is False
        
        # Retrain or train new files as required
        print(f"Training {img_path.name}")
        feature = fe.extract(Image.open(img_path))
        np.save(feature_path, feature)
        print(f"Feature saved at: {feature_path}")
        
        # Increment trained images count for accurate progress calculation
        trained_images_count += 1
        
        # Update progress based on total images needing training (retrained or new)
        progress_percentage = (trained_images_count / total_images) * 100
        training_status1['progress'] = progress_percentage
        print(f"Progress: {progress_percentage:.2f}%")

    # Finalize training status
    training_status1['status'] = 'completed'
    training_status1['progress'] = 100
    # Reload features and paths
    global features
    features.clear()
    global img_paths
    img_paths.clear()
    for feature_path in Path(FEATURE_FOLDER_BASE).glob("*.npy"):
        features.append(np.load(feature_path))
        img_paths.append(Path("./static/featureimg") / (feature_path.stem + ".jpg"))
    features = np.array(features)
    print(f"Training completed on folder: {folder_name}")

@app.route('/train-model', methods=['POST'])
def train():
    folder_name = request.form.get('folderName')
    model_name = request.form.get('modelName')
    force_retraining = request.form.get('force_retraining') == 'true'
    print("Force retraining:", force_retraining)
    print("Folder:", folder_name, "Model:", model_name)
    
    initialize_extractor(model_name)
    feature_path_initialiser(model_name)
    
    # Start model training in a separate thread
    thread = Thread(target=model_training_task1, args=(folder_name, force_retraining))
    thread.start()
    return jsonify({'message': 'Model training started.'}), 200

@app.route('/training-status', methods=['GET'])
def training_status_endpoint1():
    return jsonify(training_status1)

#=============================================================================================================
                                #Visiting card extraction
#============================================================================================================= 
@app.route('/card', methods=['GET', 'POST'])
def card():
    features = get_features()
    
    if not features:
        message1 = "No features are available to be used"
    else:
        message1 = None

    return render_template('card.html',features=features,message1=message1)


@app.route('/upload_card', methods=['POST'])
def upload_card():
    features = get_features()
    if request.method == 'POST':
        if 'query_image' not in request.files:
            return redirect(request.url)
        
        file = request.files['query_image']
        if file.filename == '':
            return redirect(request.url)

        if file:
            # Open and process image
            input_image = Image.open(file)
            
            # Call the extractor function to get the data
            extracted_data = extract_data_from_image(input_image)
            
            # Pass results to the result page
            return render_template(
                'card.html',
                features=features,
                image=file.filename,
                website=extracted_data['website_url'],
                email=extracted_data['email_address'],
                pincode=extracted_data['pincode'],
                phone_numbers=extracted_data['phone_numbers'],
                card_holder=extracted_data['first_name'],
                company_name=extracted_data['company_name'],
                street=extracted_data['street_address'],
                city=extracted_data['city'],
                state=extracted_data['state'],
                country=extracted_data['country'],
                designation=extracted_data['designation']
            )
       
            

#=============================================================================================================
                                # Image to Sketch
#============================================================================================================= 

def enhance_contrast(image):
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
    return clahe.apply(image)

def sharpen_edges(image):
    laplacian = cv2.Laplacian(image, cv2.CV_64F)
    sharpened = cv2.convertScaleAbs(laplacian)
    return cv2.addWeighted(image, 1.5, sharpened, -0.5, 0)

def convert_to_high_quality_sketch(image):
    gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    contrast_enhanced = enhance_contrast(gray_image)
    sharpened_image = sharpen_edges(contrast_enhanced)
    inverted_image = cv2.bitwise_not(sharpened_image)
    blurred = cv2.GaussianBlur(inverted_image, (15, 15), sigmaX=10, sigmaY=10)
    inverted_blurred = cv2.bitwise_not(blurred)
    sketch_image = cv2.divide(sharpened_image, inverted_blurred, scale=256.0)
    return sketch_image

def image_to_base64(image):
    buffer = BytesIO()
    image.save(buffer, format="PNG")
    return base64.b64encode(buffer.getvalue()).decode("utf-8")

@app.route('/sketch', methods=['GET', 'POST'])
def sketch():
    features = get_features()
    if request.method == 'POST':
        uploaded_file = request.files['image']
        if uploaded_file:
            # Convert the uploaded file to a numpy array
            original_image = Image.open(uploaded_file)
            image_array = np.array(original_image)

            # Convert to a high-quality sketch
            sketch_image = convert_to_high_quality_sketch(image_array)
            sketch_pil_image = Image.fromarray(sketch_image)

            # Convert both images to Base64 strings
            original_image_base64 = image_to_base64(original_image)
            sketch_image_base64 = image_to_base64(sketch_pil_image)

            return render_template(
                'sketch.html',
                original_image_data=original_image_base64,
                sketch_image_data=sketch_image_base64,
                features=features
            )
    return render_template('sketch.html',features=features)


#=============================================================================================================
                                # COMING SOON PROJECTS FEATURES
#============================================================================================================= 

if __name__ == '__main__':
    # app.run(debug=True)
    app.run("0.0.0.0",port=5000)
