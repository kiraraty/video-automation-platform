"""Instagram发布服务"""

from instagrapi import Client
from typing import List, Dict

class InstagramService:
    def __init__(self, username: str, password: str):
        self.client = Client()
        self.client.login(username, password)

    def post_photo(self, image_path: str, caption: str) -> Dict:
        """发布单张图片"""
        try:
            media = self.client.photo_upload(image_path, caption)
            return {"success": True, "media_id": media.pk}
        except Exception as e:
            return {"success": False, "error": str(e)}

    def post_album(self, image_paths: List[str], caption: str) -> Dict:
        """发布多图（最多10张）"""
        try:
            media = self.client.album_upload(image_paths[:10], caption)
            return {"success": True, "media_id": media.pk}
        except Exception as e:
            return {"success": False, "error": str(e)}
