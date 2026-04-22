from typing import List
from openai import OpenAI
from core.config.settings import settings


class ScriptService:
    def __init__(self):
        self.client = OpenAI(
            base_url=settings.llm_base_url,
            api_key=settings.llm_api_key
        )

    def generate(self, topic: str) -> List[str]:
        if not settings.llm_api_key:
            raise RuntimeError("LLM_API_KEY 未配置，无法生成脚本")

        prompt = f"""为主题"{topic}"生成一个短视频脚本，包含3-5个场景。
每个场景一行，格式：场景描述
要求简洁、吸引人，适合短视频。"""

        response = self.client.chat.completions.create(
            model=settings.llm_model,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7,
        )

        script = response.choices[0].message.content.strip().split("\n")
        return [s.strip() for s in script if s.strip()]
