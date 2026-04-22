"""小红书登录服务"""

import requests
import base64
from typing import Dict

class XiaohongshuLoginService:
    def __init__(self):
        self.base_url = "https://edith.xiaohongshu.com"
        self.session = requests.Session()
        self.session.headers.update({
            "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36",
            "Content-Type": "application/json"
        })

    def get_qrcode(self) -> Dict:
        """获取登录二维码"""
        try:
            # 请求生成二维码
            response = self.session.post(
                f"{self.base_url}/api/sns/web/v1/login/qrcode/create",
                json={}
            )
            data = response.json()

            if data.get("success"):
                qr_id = data["data"]["qr_id"]
                qr_code = data["data"]["code"]

                return {
                    "qr_id": qr_id,
                    "qr_code": qr_code,
                    "qr_image": f"https://ci.xiaohongshu.com/qrcode?code={qr_code}"
                }

            return {"error": "获取二维码失败"}
        except Exception as e:
            return {"error": str(e)}

    def check_qrcode_status(self, qr_id: str) -> Dict:
        """检查二维码扫码状态"""
        try:
            response = self.session.post(
                f"{self.base_url}/api/sns/web/v1/login/qrcode/status",
                json={"qr_id": qr_id}
            )
            data = response.json()
            return data
        except Exception as e:
            return {"error": str(e)}
