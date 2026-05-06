import os
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

FRAME_SIZE = (224, 224)
LIVE_FRAME_BATCH = 9
VIDEO_FRAME_BATCH = 27
COLLAGE_GRID = (3, 3)
