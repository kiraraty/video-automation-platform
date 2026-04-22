import json
from typing import List, Dict
from openai import OpenAI
from core.config.settings import settings


class StoryboardService:
    def __init__(self):
        self.client = OpenAI(
            base_url=settings.llm_base_url,
            api_key=settings.llm_api_key
        )

    def generate(self, script: List[str]) -> List[Dict]:
        if not settings.llm_api_key:
            raise RuntimeError("LLM_API_KEY 未配置，无法生成分镜")

        prompt = f"""将以下脚本转换为视频分镜，每个场景包含：
- scene: 场景编号
- prompt: 视频生成提示词（英文，描述画面内容）
- duration: 时长（秒）

脚本：
{chr(10).join(f'{i+1}. {s}' for i, s in enumerate(script))}

返回JSON数组格式。"""

        response = self.client.chat.completions.create(
            model=settings.llm_model,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7,
        )

        try:
            content = response.choices[0].message.content.strip()
            if content.startswith("```"):
                content = content.split("```")[1].replace("json", "").strip()
            return json.loads(content)
        except Exception:
            return [
                {"scene": i, "prompt": s, "duration": 4}
                for i, s in enumerate(script)
            ]
