# Image Analysis Backend

Backend service for uploading and analyzing images.

## Features
- **Image Upload**: Upload JPEG/PNG images (max 5MB).
- **Analysis**: Mock AI analysis returning skin type and issues.
- **Security**: Basic API Key authentication.
- **Storage**: Local file system storage.

## Requirements
- Python 3.11+
- Docker (optional)

## Setup & Run

### Local Dev
1. Create a virtual environment:
   ```bash
   python3 -m venv .venv
   ```
2. Activate the virtual environment:
   ```bash
   source .venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the server:
   ```bash
   uvicorn app.main:app --reload
   ```
5. API Documentation available at: `http://127.0.0.1:8000/docs`

### Docker
1. Build image:
   ```bash
   docker build -t image-analysis-backend .
   ```
2. Run container:
   ```bash
   docker run -p 8000:8000 image-analysis-backend
   ```

## Configuration
Create a `.env` file (you can copy `.env.example`) to configure the application:
   ```bash
   cp .env.example .env
   ```

Environment variables:
- `API_KEY`: Secret key for authentication (**Required**)
- `UPLOAD_DIR`: Directory to store images (default: "uploads")
- `MAX_FILE_SIZE`: Max file size in bytes (default: 5MB)

## Endpoints

### `POST /upload`
Upload an image file.
- Header: `X-API-Key: <your_key>`
- Return: `{"image_id": "..."}`

### `POST /analyze`
Analyze an uploaded image.
- Header: `X-API-Key: <your_key>`
- Body: `{"image_id": "..."}`
- Return: `{"image_id": "...", "skin_type": "...", "issues": [...], "confidence": ...}`
