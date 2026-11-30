import json
from urllib.parse import urlencode
from urllib.request import urlopen


def video_title(video_id: str) -> str | None:
    query = urlencode({"url": f"https://www.youtube.com/watch?v={video_id}", "format": "json"})
    try:
        with urlopen(f"https://www.youtube.com/oembed?{query}", timeout=3) as response:
            metadata = json.load(response)
    except (OSError, ValueError):
        return None
    title = metadata.get("title") if isinstance(metadata, dict) else None
    if isinstance(title, str) and 0 < len(title.strip()) <= 200:
        return title.strip()
    return None
