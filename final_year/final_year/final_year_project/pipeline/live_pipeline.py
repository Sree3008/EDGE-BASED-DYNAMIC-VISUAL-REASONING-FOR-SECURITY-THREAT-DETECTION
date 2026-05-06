from core.frame_selector import select_top_motion_frames
from core.collage_builder import build_collage
from ai.gemini_client import GeminiClient
from utils.image_utils import compute_motion_heatmap

def run_live_inference(frames, return_visuals=False):
    selected = select_top_motion_frames(frames, 9)
    collage = build_collage(selected)

    gemini = GeminiClient()
    result = gemini.analyze_images([collage])

    if not return_pythonvisuals:
        return result, collage

    heatmaps = []
    for i in range(1, len(selected)):
        heatmaps.append(
            compute_motion_heatmap(selected[i-1], selected[i])
        )

    return result, collage, selected, heatmaps
