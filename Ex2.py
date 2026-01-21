import numpy as np
import cv2 # pyright: ignore[reportMissingImports]

def brighten(img, b, func):
    if func == "np":
        result = np.add(img, b)
        result = np.clip(result, 0, 255).astype(np.uint8)
    elif func == "cv2":
        result = cv2.add(img, np.uint8(b))
    else:
        raise ValueError("func must be 'np' or 'cv2'")
    
    return result


