from typing import Any, Dict, List
from cortex.modules.text.text_processor import TextProcessor
from cortex.modules.image.image_processor import ImageProcessor
from cortex.modules.video.video_processor import VideoProcessor

class MultiModalRouter:
    """
    Routes input to the appropriate modality processor and handles fusion.
    """

    def __init__(self):
        self.text_processor = TextProcessor()
        self.image_processor = ImageProcessor()
        self.video_processor = VideoProcessor()

    def process(self, data: Any, modality: str) -> Dict[str, Any]:
        if modality == "text":
            return {"modality": "text", "chunks": self.text_processor.chunk(data)}
        elif modality == "image":
            return {"modality": "image", "features": self.image_processor.extract_features(data)}
        elif modality == "video":
            return {"modality": "video", "frames": self.video_processor.extract_frames(data)}
        else:
            raise ValueError(f"Unsupported modality: {modality}")
