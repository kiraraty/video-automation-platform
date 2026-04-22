from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
import os
import uuid

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

app = FastAPI(
    title="AI Video Automation Platform",
    description="Public prototype focused on video storyboard analysis.",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class VideoAnalyzeRequest(BaseModel):
    url: str
    threshold: Optional[float] = 27.0


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.post("/api/video/analyze")
async def analyze_video(request: VideoAnalyzeRequest):
    from video_downloader import VideoDownloader
    from services.video_understanding_service.service import VideoUnderstandingService

    download_dir = os.path.join(BASE_DIR, "downloads")

    video_files = (
        [
            f
            for f in os.listdir(download_dir)
            if f.endswith((".mp4", ".mkv", ".avi", ".mov", ".webm"))
        ]
        if os.path.exists(download_dir)
        else []
    )

    if not video_files:
        downloader = VideoDownloader(output_dir=download_dir)
        download_path = downloader.download(request.url)
        if not download_path:
            return {"error": "视频下载失败"}
        video_files = [
            f
            for f in os.listdir(download_path)
            if f.endswith((".mp4", ".mkv", ".avi", ".mov", ".webm"))
        ]

    if not video_files:
        return {"error": "未找到视频文件"}

    video_path = os.path.join(download_dir, video_files[0])

    service = VideoUnderstandingService()
    storyboard = service.analyze_video_storyboard(video_path, request.threshold)

    task_id = str(uuid.uuid4())
    storage_dir = os.path.join(BASE_DIR, "storage")
    os.makedirs(storage_dir, exist_ok=True)
    csv_path = os.path.join(storage_dir, f"storyboard_{task_id}.csv")
    service.export_csv(storyboard, csv_path)

    return {
        "task_id": task_id,
        "video_path": video_path,
        "storyboard": storyboard,
        "csv_download_url": f"/api/video/download/{task_id}",
    }


@app.get("/api/video/download/{task_id}")
async def download_storyboard_csv(task_id: str):
    storage_dir = os.path.join(BASE_DIR, "storage")
    csv_path = os.path.join(storage_dir, f"storyboard_{task_id}.csv")
    if not os.path.exists(csv_path):
        return {"error": "文件不存在"}
    return FileResponse(
        csv_path, media_type="text/csv", filename=f"storyboard_{task_id}.csv"
    )
