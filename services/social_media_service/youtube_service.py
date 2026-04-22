"""YouTube发布服务"""

from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload
from typing import Dict

class YouTubeService:
    def __init__(self, api_key: str):
        self.youtube = build('youtube', 'v3', developerKey=api_key)

    def upload_video(self, video_path: str, title: str, description: str, tags: list = None) -> Dict:
        """上传视频到YouTube"""
        try:
            body = {
                'snippet': {
                    'title': title[:100],
                    'description': description[:5000],
                    'tags': tags[:500] if tags else [],
                    'categoryId': '22'
                },
                'status': {'privacyStatus': 'public'}
            }

            media = MediaFileUpload(video_path, chunksize=-1, resumable=True)
            request = self.youtube.videos().insert(
                part=','.join(body.keys()),
                body=body,
                media_body=media
            )
            response = request.execute()
            return {"success": True, "video_id": response['id']}
        except Exception as e:
            return {"success": False, "error": str(e)}
