from typing import List, Dict
import os
import httpx
from core.config.settings import settings

class VideoGenerationService:
    def __init__(self, storage_path: str):
        self.storage_path = storage_path
        self.comfyui_url = settings.comfyui_url

    def generate(self, storyboard: List[Dict]) -> List[str]:
        video_paths = []

        for i, scene in enumerate(storyboard):
            prompt = scene.get("prompt", "")
            duration = scene.get("duration", 4)

            # TODO: 调用 ComfyUI API 生成视频
            # workflow = self._build_workflow(prompt, duration)
            # response = httpx.post(f"{self.comfyui_url}/prompt", json={"prompt": workflow})

            path = os.path.join(self.storage_path, "videos", f"scene_{i}.mp4")
            video_paths.append(path)

        return video_paths

    def _build_workflow(self, prompt: str, duration: int) -> dict:
        # ComfyUI workflow 模板
        return {
            "prompt": prompt,
            "duration": duration,
            # 完整的 ComfyUI workflow JSON
        }
