"""小红书图文创作服务"""

import os
from typing import List, Dict

import requests
from openai import OpenAI
from core.config.settings import settings


class XiaohongshuContentService:
    def __init__(self, storage_path: str):
        self.storage_path = storage_path
        self.flow2api_client = None
        self.llm_client = None

        if settings.flow2api_api_key:
            self.flow2api_client = OpenAI(
                base_url=settings.flow2api_base_url,
                api_key=settings.flow2api_api_key,
            )

        if settings.llm_api_key:
            self.llm_client = OpenAI(
                base_url=settings.llm_base_url,
                api_key=settings.llm_api_key,
            )

    def generate_content(self, topic: str) -> Dict:
        """生成小红书图文内容"""
        copywriting = self._generate_copywriting(topic)
        images = self._generate_images(copywriting["prompts"])

        return {
            "title": copywriting["title"],
            "content": copywriting["content"],
            "tags": copywriting["tags"],
            "images": images,
        }

    def _generate_copywriting(self, topic: str) -> Dict:
        """生成小红书文案"""
        if self.llm_client is None:
            raise RuntimeError("LLM_API_KEY 未配置，无法生成小红书文案")

        prompt = f"""为小红书生成一篇关于"{topic}"的图文内容：
1. 标题（吸引人，20字以内）
2. 正文（800字左右，分段，emoji）
3. 标签（5-8个）
4. 图片提示词（3-5张图的描述）

格式：
标题：xxx
正文：xxx
标签：#tag1 #tag2
图片1：描述
图片2：描述"""

        response = self.llm_client.chat.completions.create(
            model="kimi-k2.5",
            messages=[{"role": "user", "content": prompt}],
        )

        content = response.choices[0].message.content
        return self._parse_copywriting(content)

    def _generate_images(self, prompts: List[str]) -> List[str]:
        """使用 flow2api 生成图片"""
        if self.flow2api_client is None:
            raise RuntimeError("FLOW2API_API_KEY 未配置，无法生成配图")

        image_paths = []

        for i, prompt in enumerate(prompts):
            response = self.flow2api_client.images.generate(
                model="imagen-3.0-generate-001",
                prompt=prompt,
                n=1,
                size="1024x1024",
            )

            image_url = response.data[0].url
            image_path = os.path.join(self.storage_path, "images", f"xhs_{i}.png")
            self._download_image(image_url, image_path)
            image_paths.append(image_path)

        return image_paths

    def _parse_copywriting(self, content: str) -> Dict:
        """解析文案内容"""
        lines = content.split("\n")
        result = {
            "title": "",
            "content": "",
            "tags": [],
            "prompts": [],
        }

        for line in lines:
            if line.startswith("标题："):
                result["title"] = line.replace("标题：", "").strip()
            elif line.startswith("正文："):
                result["content"] = line.replace("正文：", "").strip()
            elif line.startswith("标签："):
                tags = line.replace("标签：", "").strip().split()
                result["tags"] = tags
            elif line.startswith("图片"):
                prompt = line.split("：", 1)[1].strip()
                result["prompts"].append(prompt)

        return result

    def publish_note(
        self, title: str, content: str, images: List[str], tags: List[str]
    ) -> Dict:
        """发布小红书笔记（需要通过 MCP 调用）"""
        return {
            "title": title[:20],
            "content": content[:1000],
            "images": images,
            "tags": tags,
        }

    def _download_image(self, url: str, path: str):
        """下载图片"""
        os.makedirs(os.path.dirname(path), exist_ok=True)
        response = requests.get(url, timeout=30)
        with open(path, "wb") as f:
            f.write(response.content)
