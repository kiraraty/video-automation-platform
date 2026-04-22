from typing import List, Dict

class TaggingService:
    def tag(self, captions: List[Dict]) -> List[Dict]:
        tags = []
        for caption in captions:
            words = caption.get("description", "").lower().split()
            tags.append({
                "time": caption.get("time", 0),
                "tags": [w for w in words if len(w) > 3][:5]
            })
        return tags
