import google.generativeai as genai
from config.settings import GEMINI_API_KEY
from utils.image_utils import cv2_to_pil

class GeminiClient:
    def __init__(self):
        genai.configure(api_key=GEMINI_API_KEY)
        self.model = genai.GenerativeModel("gemini-2.5-flash")

    def analyze_images(self, images):
        prompt = """
        You are a surveillance AI.
        Detect domestic crimes such as house break-in, stealing,
        or suspicious activity. Only critical anomalies to be reported not just a suspicious person walking or anything like that.

        Respond strictly as:
        Anomaly: Yes/No
        Reason: <one line>
        """

        pil_images = [cv2_to_pil(img) for img in images]

        response = self.model.generate_content(
            [prompt, *pil_images]
        )
        return response.text.strip()
