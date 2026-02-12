# Feature Extraction Models

This directory contains the implementations for various deep learning models used to extract feature vectors (embeddings) from images for the Image Search functionality.

## 🧠 Supported Models

### 1. EfficientNetB0 (`EfficientNetB0.py`)
- **Architecture**: Part of the EfficientNet family that scales all dimensions of the network using a compound coefficient.
- **Output**: 1280-dimensional feature vector (global average pooling).
- **Pros**: Highly efficient with a good balance between accuracy and performance.

### 2. ResNet50 (`ResNet50.py`)
- **Architecture**: A 50-layer Residual Network that uses "identity shortcut connections" to skip blocks of convolutional layers.
- **Output**: 2048-dimensional feature vector.
- **Pros**: Very robust and widely used as a benchmark for image feature extraction.

### 3. VGG19 (`VGG19.py`)
- **Architecture**: A deep convolutional network with 19 layers using small (3x3) convolution filters.
- **Output**: 512-dimensional feature vector (from the last pooling layer).
- **Pros**: Simple architecture, excellent for capturing fine-grained visual details.

## ⚙️ How it works

Each model class follows a standard interface:
1. **Initialization**: Loads the pre-trained model with `imagenet` weights and removes the top classification layer.
2. **Extraction**:
   - Resizes the input image to `224x224`.
   - Preprocesses the image according to the specific model's requirements.
   - Performs a forward pass to get the feature vector from the final pooling layer.
   - **Normalization**: Returns an L2-normalized vector, allowing for direct similarity comparison using Cosine Similarity or Euclidean distance.

## 🛠️ Usage

To initialize a model in Python:

```python
from model.ResNet50 import FeatureExtractor_ResNet50

fe = FeatureExtractor_ResNet50()
img = Image.open("path/to/image.jpg")
feature_vector = fe.extract(img)
```
