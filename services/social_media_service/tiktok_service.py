"""TikTok发布服务"""

import requests
from typing import Dict

class TikTokService:
    def __init__(self, access_token: str):
        self.access_token = access_token
        self.base_url = "https://open.tiktokapis.com/v2"

    def upload_video(self, video_path: str, title: str, privacy_level: str = "PUBLIC_TO_EVERYONE") -> Dict:
        """上传视频到TikTok"""
        try:
            # 初始化上传
            init_response = requests.post(
                f"{self.base_url}/post/publish/video/init/",
                headers={"Authorization": f"Bearer {self.access_token}"},
                json={"post_info": {"title": title, "privacy_level": privacy_level}}
            )

            if init_response.status_code != 200:
                return {"success": False, "error": "初始化失败"}

            upload_url = init_response.json()["data"]["upload_url"]
            publish_id = init_response.json()["data"]["publish_id"]

            # 上传视频文件
            with open(video_path, 'rb') as f:
                upload_response = requests.put(upload_url, data=f)

            if upload_response.status_code == 200:
                return {"success": True, "publish_id": publish_id}
            return {"success": False, "error": "上传失败"}
        except Exception as e:
            return {"success": False, "error": str(e)}
