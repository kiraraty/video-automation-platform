#!/usr/bin/env python3
"""多平台视频下载器 - 集成专用工具"""

import os
import sys
import subprocess
from urllib.parse import urlparse


class VideoDownloader:
    def __init__(self, output_dir="./downloads"):
        self.output_dir = output_dir
        os.makedirs(self.output_dir, exist_ok=True)

    def detect_platform(self, url: str) -> str:
        """检测视频平台"""
        domain = urlparse(url).netloc.lower()

        if "douyin" in domain or "tiktok" in domain:
            return "douyin"
        elif "kuaishou" in domain:
            return "kuaishou"
        elif "xiaohongshu" in domain or "xhslink" in domain:
            return "xiaohongshu"
        elif "bilibili" in domain:
            return "bilibili"
        elif "youtube" in domain or "youtu.be" in domain:
            return "youtube"
        elif "twitter" in domain or "x.com" in domain:
            return "twitter"
        elif "instagram" in domain:
            return "instagram"
        else:
            return "unknown"

    def download_bilibili(self, url: str) -> str:
        """B站专用下载（BBDown）"""
        print("使用 BBDown 下载 B站视频...")
        cmd = ["BBDown", url, "-d", self.output_dir]

        try:
            subprocess.run(cmd, check=True)
            return self.output_dir
        except FileNotFoundError:
            print("未安装 BBDown，尝试使用 yt-dlp...")
            return self._download_ytdlp(url)

    def download_xiaohongshu(self, url: str) -> str:
        """小红书专用下载"""
        print("小红书下载功能开发中，使用 yt-dlp 尝试...")
        return self._download_ytdlp(url)

    def _download_ytdlp(self, url: str) -> str:
        """通用下载（yt-dlp）"""
        output_template = os.path.join(self.output_dir, "%(title)s.%(ext)s")
        cmd = ["yt-dlp", "-o", output_template, url]

        subprocess.run(cmd, check=True)
        return self.output_dir

    def download(self, url: str) -> str:
        """智能下载 - 自动选择工具"""
        platform = self.detect_platform(url)
        print(f"检测到平台: {platform}")
        print(f"开始下载: {url}")

        try:
            if platform == "bilibili":
                return self.download_bilibili(url)
            elif platform == "xiaohongshu":
                return self.download_xiaohongshu(url)
            else:
                return self._download_ytdlp(url)
        except Exception as e:
            print(f"❌ 下载失败: {e}")
            return None


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("用法: python video_downloader.py <视频链接>")
        sys.exit(1)

    downloader = VideoDownloader()
    result = downloader.download(sys.argv[1])
    if result:
        print(f"✅ 下载完成，保存在: {result}")
