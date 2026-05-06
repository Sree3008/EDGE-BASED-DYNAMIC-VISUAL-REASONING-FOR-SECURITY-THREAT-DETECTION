import cv2
from PIL import Image
import numpy as np

def cv2_to_pil(cv2_image: np.ndarray) -> Image.Image:
    """
    Convert OpenCV BGR image to PIL RGB image
    """
    rgb = cv2.cvtColor(cv2_image, cv2.COLOR_BGR2RGB)
    return Image.fromarray(rgb)

def compute_motion_heatmap(prev_frame, curr_frame):
    """
    Returns a heatmap highlighting motion regions
    """
    prev_gray = cv2.cvtColor(prev_frame, cv2.COLOR_BGR2GRAY)
    curr_gray = cv2.cvtColor(curr_frame, cv2.COLOR_BGR2GRAY)

    diff = cv2.absdiff(prev_gray, curr_gray)

    diff = cv2.GaussianBlur(diff, (9, 9), 0)
    norm = cv2.normalize(diff, None, 0, 255, cv2.NORM_MINMAX)

    heatmap = cv2.applyColorMap(norm, cv2.COLORMAP_JET)
    return heatmap