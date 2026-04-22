import os
import csv
import tempfile
import subprocess
from pathlib import Path
from typing import List, Dict, Optional
from core.config.settings import settings

try:
    import dashscope
    from dashscope import MultiModalConversation

    DASHSCOPE_AVAILABLE = True
except ImportError:
    DASHSCOPE_AVAILABLE = False

try:
    from scenedetect import open_video, SceneManager, ContentDetector
    from scenedetect.scene_manager import save_images

    SCENEDETECT_AVAILABLE = True
except ImportError:
    SCENEDETECT_AVAILABLE = False

SYSTEM_PROMPT = """你是一个专业的影视剧本拆解专家。我将给你提供视频某一个分镜的关键帧画面。请你用专业的导演语言，描述这个分镜的内容。
请直接输出一段话，包含：1. 景别（如全景、中景、特写）；2. 镜头运动（推拉摇移、固定镜头等）；3. 主体动作和表情变化；4. 场景的氛围和情绪。语言精炼，不要废话。"""


class VideoUnderstandingService:
    def __init__(self):
        self.api_key = settings.dashscope_api_key
        self.model = settings.vl_model

        if self.api_key and DASHSCOPE_AVAILABLE:
            dashscope.api_key = self.api_key

    def detect_scenes(self, video_path: str, threshold: float = 27.0) -> List[Dict]:
        if not SCENEDETECT_AVAILABLE:
            return self._fallback_scene_detection(video_path)

        video = open_video(video_path)
        scene_manager = SceneManager()
        scene_manager.add_detector(ContentDetector(threshold=threshold))

        scene_manager.detect_scenes(video)
        scene_list = scene_manager.get_scene_list()

        temp_dir = Path("./temp")
        temp_dir.mkdir(exist_ok=True)

        save_images(
            scene_list=scene_list,
            video=video,
            num_images=1,
            image_name_template="scene_$SCENE_NUMBER",
            output_dir=str(temp_dir),
        )

        scenes = []
        for idx, (start_time, end_time) in enumerate(scene_list, start=1):
            scenes.append(
                {
                    "scene_id": idx,
                    "start_time": start_time.get_seconds(),
                    "end_time": end_time.get_seconds(),
                    "duration": (end_time - start_time).get_seconds(),
                    "keyframe_path": str(temp_dir / f"scene_{idx:03d}-01.jpg"),
                    "description": "",
                }
            )

        return scenes

    def _fallback_scene_detection(
        self, video_path: str, interval: int = 3
    ) -> List[Dict]:
        frames = []
        output_dir = tempfile.mkdtemp()

        try:
            cmd = [
                "ffmpeg",
                "-i",
                video_path,
                "-vf",
                f"fps=1/{interval}",
                "-q:v",
                "2",
                f"{output_dir}/frame_%04d.jpg",
            ]
            subprocess.run(cmd, capture_output=True, check=True)

            for f in sorted(os.listdir(output_dir)):
                if f.endswith(".jpg"):
                    frame_num = int(f.split("_")[1].split(".")[0])
                    frames.append(
                        {
                            "scene_id": frame_num,
                            "start_time": (frame_num - 1) * interval,
                            "end_time": frame_num * interval,
                            "duration": interval,
                            "keyframe_path": os.path.join(output_dir, f),
                            "description": "",
                        }
                    )
        except (subprocess.CalledProcessError, FileNotFoundError):
            pass

        return frames

    def describe_frame_with_vlm(self, frame_path: str) -> str:
        if not self.api_key or not DASHSCOPE_AVAILABLE:
            return "未配置百炼API Key，无法生成描述"

        try:
            keyframe_path = Path(frame_path)
            if not keyframe_path.exists():
                return "关键帧文件不存在"

            messages = [
                {"role": "system", "content": [{"text": SYSTEM_PROMPT}]},
                {
                    "role": "user",
                    "content": [
                        {"image": f"file://{keyframe_path.absolute()}"},
                        {"text": "请描述这个画面"},
                    ],
                },
            ]

            response = MultiModalConversation.call(model=self.model, messages=messages)

            if response.status_code == 200:
                return response.output.choices[0].message.content[0]["text"]
            else:
                return f"[生成失败: {response.message}]"
        except Exception as e:
            return f"[错误: {str(e)}]"

    def analyze_video_storyboard(
        self, video_path: str, threshold: float = 27.0
    ) -> List[Dict]:
        scenes = self.detect_scenes(video_path, threshold)

        if not scenes:
            scenes = self._fallback_scene_detection(video_path, interval=3)

        if not scenes:
            return []

        for scene in scenes:
            if scene.get("keyframe_path"):
                scene["description"] = self.describe_frame_with_vlm(
                    scene["keyframe_path"]
                )

        return scenes

    def export_csv(self, storyboard: List[Dict], output_path: str) -> str:
        with open(output_path, "w", newline="", encoding="utf-8-sig") as f:
            writer = csv.writer(f)
            writer.writerow(
                [
                    "场景编号",
                    "开始时间(秒)",
                    "结束时间(秒)",
                    "时长(秒)",
                    "时间码",
                    "场景描述",
                ]
            )

            for scene in storyboard:
                start = scene.get("start_time", 0)
                writer.writerow(
                    [
                        scene.get("scene_id", ""),
                        round(scene.get("start_time", 0), 2),
                        round(scene.get("end_time", 0), 2),
                        round(scene.get("duration", 0), 2),
                        self._format_time(int(start)),
                        scene.get("description", ""),
                    ]
                )

        return output_path

    def _format_time(self, seconds: int) -> str:
        mins = seconds // 60
        secs = seconds % 60
        return f"{mins:02d}:{secs:02d}"

    def analyze(self, video_path: str) -> List[Dict]:
        return self.analyze_video_storyboard(video_path)
