from fastapi import FastAPI, UploadFile, File, HTTPException
from typing import List
import os
import requests
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse

app = FastAPI()

# إعداد CORS
origins = [
    "http://localhost",
    "http://localhost:8000",
    "http://127.0.0.1",
    "http://127.0.0.1:8000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_DIRECTORY = "uploaded_videos"
os.makedirs(UPLOAD_DIRECTORY, exist_ok=True)

# *** حدّث هذه الروابط حسب رابط ngrok عند تشغيل Colab ***
COLAB_API_URL = "https://e4192953a31c.ngrok-free.app/process_video"
COLAB_GET_FRAMES_URL = "https://e4192953a31c.ngrok-free.app/get_processed_frames"

@app.get("/api")
async def read_root_api():
    return {"message": "Welcome to Child Behavior Analysis Backend API!"}

@app.post("/upload_video/")
async def upload_video(video_file: UploadFile = File(...)):
    try:
        file_location = os.path.join(UPLOAD_DIRECTORY, video_file.filename)
        with open(file_location, "wb+") as file_object:
            file_object.write(await video_file.read())

        print(f"Video '{video_file.filename}' saved temporarily to {file_location}")

        with open(file_location, "rb") as f:
            colab_response = requests.post(
                COLAB_API_URL,
                files={'video': (video_file.filename, f, video_file.content_type)},
                timeout=300
            )

        os.remove(file_location)
        print(f"Temporary video '{file_location}' removed after sending to Colab.")

        colab_response.raise_for_status()

        colab_results = colab_response.json()
        print(f"Successfully received response from Colab: {colab_results}")

        return {
            "message": "Video processed and analyzed successfully",
            "analysis_results": colab_results
        }

    except requests.exceptions.RequestException as e:
        print(f"Error connecting to Colab API: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to connect to analysis service: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        raise HTTPException(status_code=500, detail=f"Internal server error: {e}")


# -------------------------------------------------------------
# خدمة الملفات الثابتة
app.mount("/frontend_assets", StaticFiles(directory="frontend_files"), name="frontend_assets")

# تقديم الصفحة الرئيسية
@app.get("/", response_class=HTMLResponse)
async def serve_frontend_html():
    try:
        with open("frontend_files/Qwen_html_20250728_fu5r8u6yc.html", "r", encoding="utf-8") as f:
            html_content = f.read()
        return HTMLResponse(content=html_content)
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="Frontend HTML file not found.")


# -------------------------------------------------------------
# نقطة نهاية جديدة للحصول على روابط الصور من Colab
@app.get("/get_colab_frames/")
async def get_colab_processed_frames():
    try:
        response = requests.get(COLAB_GET_FRAMES_URL, timeout=30)
        response.raise_for_status()
        frames_data = response.json()
        return frames_data  # يحتوي على قائمة روابط الصور
    except requests.exceptions.RequestException as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch frames from Colab: {e}")
