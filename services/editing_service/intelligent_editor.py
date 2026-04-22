from typing import List, Dict
from services.video_understanding_service.service import VideoUnderstandingService

class IntelligentEditor:
    def __init__(self):
        self.understanding_service = VideoUnderstandingService()

    def score_clip(self, video_path: str, script_context: str) -> Dict:
        """评分单个视频片段"""
        analysis = self.understanding_service.analyze(video_path)

        # TODO: 使用 Qwen3.5-VL 进行详细分析
        score = {
            "relevance": 0.8,  # 内容相关性
            "quality": 0.9,    # 视觉质量
            "emotion": 0.7,    # 情绪强度
            "transition": 0.8, # 转场适配性
            "total": 0.0
        }

        score["total"] = (
            score["relevance"] * 0.4 +
            score["quality"] * 0.3 +
            score["emotion"] * 0.2 +
            score["transition"] * 0.1
        )

        return score

    def select_best_clips(self, candidates: List[Dict], target_count: int) -> List[Dict]:
        """从候选片段中选择最佳的"""
        scored = []
        for clip in candidates:
            score = self.score_clip(clip["path"], clip.get("script", ""))
            scored.append({**clip, "score": score})

        # 按总分排序
        scored.sort(key=lambda x: x["score"]["total"], reverse=True)

        return scored[:target_count]

    def arrange_clips(self, clips: List[Dict]) -> List[Dict]:
        """智能排列片段，控制节奏"""
        # 按照情绪曲线排列：开头高 -> 中间平稳 -> 结尾高
        arranged = []

        high_emotion = [c for c in clips if c["score"]["emotion"] > 0.7]
        mid_emotion = [c for c in clips if 0.4 <= c["score"]["emotion"] <= 0.7]

        # 开头：高情绪
        arranged.extend(high_emotion[:3])
        # 中间：平稳
        arranged.extend(mid_emotion)
        # 结尾：高情绪
        arranged.extend(high_emotion[3:])

        return arranged
