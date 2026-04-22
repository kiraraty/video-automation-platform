from typing import List
import os
import ffmpeg

class EditingService:
    def __init__(self, storage_path: str):
        self.storage_path = storage_path

    def edit(self, video_paths: List[str]) -> str:
        output = os.path.join(self.storage_path, "videos", "final.mp4")

        if not video_paths:
            return output

        if len(video_paths) == 1:
            return video_paths[0]

        # 创建临时文件列表
        list_file = os.path.join(self.storage_path, "videos", "concat_list.txt")
        with open(list_file, 'w') as f:
            for path in video_paths:
                f.write(f"file '{path}'\n")

        # 使用 FFmpeg concat
        os.system(f"ffmpeg -f concat -safe 0 -i {list_file} -c copy {output} -y")

        return output
