from celery import shared_task
from core.config.settings import settings
from services.script_service.service import ScriptService
from services.storyboard_service.service import StoryboardService
from services.video_generation_service.service import VideoGenerationService
from services.editing_service.service import EditingService
from services.editing_service.intelligent_editor import IntelligentEditor
from services.tts_service.service import TTSService
from services.subtitle_service.service import SubtitleService

@shared_task
def generate_video_task(topic: str, target_duration: int = 600):
    """
    生成视频任务
    target_duration: 目标时长（秒），默认600秒=10分钟
    """
    script_service = ScriptService()
    storyboard_service = StoryboardService()
    video_service = VideoGenerationService(settings.storage_path)
    editing_service = EditingService(settings.storage_path)
    intelligent_editor = IntelligentEditor()
    tts_service = TTSService(settings.storage_path)
    subtitle_service = SubtitleService(settings.storage_path)

    # 1. 生成脚本
    script = script_service.generate(topic)

    # 2. 生成分镜（生成更多候选）
    storyboard = storyboard_service.generate(script)
    candidate_count = int(target_duration / 8 * 1.5)  # 生成1.5倍候选
    storyboard = storyboard[:candidate_count]

    # 3. 生成视频片段
    video_paths = video_service.generate(storyboard)
    candidates = [{"path": p, "script": storyboard[i].get("prompt", "")}
                  for i, p in enumerate(video_paths)]

    # 4. 智能剪辑：评分、筛选、排列
    target_clips = int(target_duration / 10)
    best_clips = intelligent_editor.select_best_clips(candidates, target_clips)
    arranged_clips = intelligent_editor.arrange_clips(best_clips)

    # 5. 合并视频
    final_paths = [c["path"] for c in arranged_clips]
    final_video = editing_service.edit(final_paths)

    # 6. 配音和字幕
    audio = tts_service.generate(" ".join(script))
    subtitle = subtitle_service.generate(audio)

    return {
        "video": final_video,
        "audio": audio,
        "subtitle": subtitle,
        "script": script,
        "clips_used": len(arranged_clips),
        "clips_generated": len(candidates)
    }
