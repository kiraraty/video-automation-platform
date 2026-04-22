import os

class SubtitleService:
    def __init__(self, storage_path: str):
        self.storage_path = storage_path

    def generate(self, audio_path: str, script: list = None) -> str:
        output = os.path.join(self.storage_path, "subtitles", "subtitle.srt")

        # 方案1: 从脚本直接生成（最快）
        if script:
            self._generate_from_script(script, output)
            return output

        # 方案2: 使用 Whisper 识别（更准确）
        # TODO: 接入 Whisper API
        # import whisper
        # model = whisper.load_model("small")
        # result = model.transcribe(audio_path)
        # self._write_srt(result["segments"], output)

        return output

    def _generate_from_script(self, script: list, output_path: str):
        """从脚本生成字幕"""
        duration_per_line = 3
        with open(output_path, "w", encoding="utf-8") as f:
            for i, line in enumerate(script):
                start = i * duration_per_line
                end = (i + 1) * duration_per_line
                f.write(f"{i + 1}\n")
                f.write(f"{self._format_time(start)} --> {self._format_time(end)}\n")
                f.write(f"{line}\n\n")

    def _format_time(self, seconds: float) -> str:
        hours = int(seconds // 3600)
        minutes = int((seconds % 3600) // 60)
        secs = int(seconds % 60)
        millis = int((seconds % 1) * 1000)
        return f"{hours:02d}:{minutes:02d}:{secs:02d},{millis:03d}"
