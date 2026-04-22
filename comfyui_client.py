"""ComfyUI API 调用示例"""

import time

import requests


class ComfyUIClient:
    def __init__(self, server_url="http://localhost:8188"):
        self.server_url = server_url

    def queue_prompt(self, workflow):
        """提交工作流到队列"""
        url = f"{self.server_url}/prompt"
        response = requests.post(url, json={"prompt": workflow}, timeout=30)
        return response.json()

    def get_history(self, prompt_id):
        """获取任务历史"""
        url = f"{self.server_url}/history/{prompt_id}"
        response = requests.get(url, timeout=30)
        return response.json()

    def get_image(self, filename, subfolder="", folder_type="output"):
        """下载生成的图片/视频"""
        url = f"{self.server_url}/view"
        params = {
            "filename": filename,
            "subfolder": subfolder,
            "type": folder_type,
        }
        response = requests.get(url, params=params, timeout=30)
        return response.content


if __name__ == "__main__":
    client = ComfyUIClient()
    workflow = {
        "3": {
            "inputs": {"text": "a beautiful landscape"},
            "class_type": "CLIPTextEncode",
        }
    }

    result = client.queue_prompt(workflow)
    prompt_id = result["prompt_id"]
    time.sleep(10)
    history = client.get_history(prompt_id)
    print(history)
