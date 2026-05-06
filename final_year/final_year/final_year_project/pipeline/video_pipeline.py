from core.frame_selector import stride_sampling
from core.collage_builder import build_collage
from ai.gemini_client import GeminiClient
from utils.image_utils import compute_motion_heatmap

def run_video_inference(frames, return_visuals=False):
    # ✅ PURE STRIDE SAMPLING
    selected = stride_sampling(
        frames,
        total_frames=27
    )

    # ---- Build collages (3 × 9) ----
    collages = []
    for i in range(0, 27, 9):
        collages.append(build_collage(selected[i:i+9]))

    gemini = GeminiClient()
    result = gemini.analyze_images(collages)

    if not return_visuals:
        return result

    # ---- Optional heatmaps (still meaningful) ----
    heatmaps = []
    for i in range(1, len(selected)):
        heatmaps.append(
            compute_motion_heatmap(selected[i-1], selected[i])
        )

    return result, selected, heatmaps
