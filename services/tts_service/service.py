import os
import asyncio
import edge_tts

class TTSService:
    def __init__(self, storage_path: str):
        self.storage_path = storage_path

    def generate(self, text: str, voice: str = "zh-CN-XiaoxiaoNeural") -> str:
        output_path = os.path.join(self.storage_path, "audio", "voice.mp3")
        os.makedirs(os.path.dirname(output_path), exist_ok=True)

        asyncio.run(self._generate_async(text, voice, output_path))
        return output_path

    async def _generate_async(self, text: str, voice: str, output_path: str):
        communicate = edge_tts.Communicate(text, voice)
        await communicate.save(output_path)
