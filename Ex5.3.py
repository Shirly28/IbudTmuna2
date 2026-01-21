import numpy as np

def normalize(src_image):
    src_float = src_image.astype(np.float32)
    min_val = np.min(src_float)
    max_val = np.max(src_float)
    if max_val != min_val:
        dst_float = (src_float - min_val) * 255.0 / (max_val - min_val)
    else:
        dst_float = src_float.copy()
    dst = np.clip(dst_float, 0, 255).astype(np.uint8)
    return dst
