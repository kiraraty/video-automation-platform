"""Twitter发布服务"""

import tweepy
from typing import List, Dict

class TwitterService:
    def __init__(self, api_key: str, api_secret: str, access_token: str, access_secret: str):
        auth = tweepy.OAuthHandler(api_key, api_secret)
        auth.set_access_token(access_token, access_secret)
        self.api = tweepy.API(auth)
        self.client = tweepy.Client(
            consumer_key=api_key,
            consumer_secret=api_secret,
            access_token=access_token,
            access_token_secret=access_secret
        )

    def post_tweet(self, text: str, images: List[str] = None) -> Dict:
        """发布推文"""
        try:
            media_ids = []
            if images:
                for image_path in images[:4]:  # Twitter最多4张图
                    media = self.api.media_upload(image_path)
                    media_ids.append(media.media_id)

            response = self.client.create_tweet(
                text=text[:280],  # Twitter字符限制
                media_ids=media_ids if media_ids else None
            )
            return {"success": True, "tweet_id": response.data['id']}
        except Exception as e:
            return {"success": False, "error": str(e)}
