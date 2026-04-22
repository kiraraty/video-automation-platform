"""统一社交媒体发布服务"""

from typing import Dict, List
from .twitter_service import TwitterService
from .instagram_service import InstagramService
from .youtube_service import YouTubeService
from .tiktok_service import TikTokService

class SocialMediaPublisher:
    def __init__(self, config: Dict):
        self.config = config
        self.twitter = None
        self.instagram = None
        self.youtube = None
        self.tiktok = None

        if config.get("twitter"):
            self.twitter = TwitterService(**config["twitter"])
        if config.get("instagram"):
            self.instagram = InstagramService(**config["instagram"])
        if config.get("youtube"):
            self.youtube = YouTubeService(**config["youtube"])
        if config.get("tiktok"):
            self.tiktok = TikTokService(**config["tiktok"])

    def publish(self, platform: str, content: str, images: List[str] = None, video: str = None) -> Dict:
        """发布到指定平台"""
        if platform == "twitter" and self.twitter:
            return self.twitter.post_tweet(content, images)
        elif platform == "instagram" and self.instagram:
            if images and len(images) > 1:
                return self.instagram.post_album(images, content)
            elif images:
                return self.instagram.post_photo(images[0], content)
        elif platform == "youtube" and self.youtube and video:
            return self.youtube.upload_video(video, content, content)
        elif platform == "tiktok" and self.tiktok and video:
            return self.tiktok.upload_video(video, content)
        return {"success": False, "error": "平台未配置或不支持"}
