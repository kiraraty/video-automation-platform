#!/usr/bin/env python3
"""视频下载器 - Web界面版本"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import subprocess
import os

app = FastAPI(title="多平台视频下载器")

class DownloadRequest(BaseModel):
    url: str
    output_dir: str = "./downloads"

@app.post("/download")
async def download_video(request: DownloadRequest):
    """下载视频"""
    os.makedirs(request.output_dir, exist_ok=True)

    output_template = os.path.join(request.output_dir, "%(title)s.%(ext)s")

    cmd = [
        "yt-dlp",
        "-o", output_template,
        "--no-playlist",
        request.url
    ]

    try:
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        return {
            "status": "success",
            "message": "下载完成",
            "output": result.stdout
        }
    except subprocess.CalledProcessError as e:
        raise HTTPException(status_code=500, detail=f"下载失败: {e.stderr}")
    except FileNotFoundError:
        raise HTTPException(status_code=500, detail="未安装 yt-dlp")

@app.get("/")
async def root():
    return {"message": "视频下载器 API", "usage": "POST /download"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)
