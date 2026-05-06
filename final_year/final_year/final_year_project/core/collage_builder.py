import cv2
import numpy as np
from config.settings import FRAME_SIZE

def build_collage(frames, grid=(3,3)):
    resized = [cv2.resize(f, FRAME_SIZE) for f in frames]
    rows = []

    idx = 0
    for _ in range(grid[0]):
        row = np.hstack(resized[idx:idx+grid[1]])
        rows.append(row)
        idx += grid[1]

    collage = np.vstack(rows)
    return collage
