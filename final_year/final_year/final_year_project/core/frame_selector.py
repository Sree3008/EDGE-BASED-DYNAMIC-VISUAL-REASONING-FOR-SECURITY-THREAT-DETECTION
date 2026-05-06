import random

import cv2
import numpy as np

def compute_motion(prev_frame, curr_frame):
    diff = cv2.absdiff(prev_frame, curr_frame)
    gray = cv2.cvtColor(diff, cv2.COLOR_BGR2GRAY)
    return np.sum(gray)

def select_top_motion_frames(frames, k):
    motions = []
    for i in range(1, len(frames)):
        score = compute_motion(frames[i-1], frames[i])
        motions.append((score, frames[i]))

    motions.sort(key=lambda x: x[0], reverse=True)
    selected = [frame for _, frame in motions[:k]]
    return selected

def uniform_random_sampling(frames, total_frames=27, seed=None):
    """
    Uniformly sample frames across the entire video timeline.

    - Divides video into equal segments
    - Randomly picks one frame from each segment
    - Guarantees temporal coverage
    """

    if seed is not None:
        random.seed(seed)

    n = len(frames)
    if n <= total_frames:
        return frames

    segment_size = n / total_frames
    selected = []

    for i in range(total_frames):
        start = int(i * segment_size)
        end = int((i + 1) * segment_size)
        end = min(end, n - 1)

        if start >= end:
            idx = start
        else:
            idx = random.randint(start, end)

        selected.append(frames[idx])

    return selected

def stride_sampling(frames_with_idx, total_frames=27):
    n = len(frames_with_idx)
    stride = max(1, n // total_frames)

    selected = []
    idx = 0

    while len(selected) < total_frames and idx < n:
        selected.append(frames_with_idx[idx])
        idx += stride

    return selected

