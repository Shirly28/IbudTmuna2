import cv2 # pyright: ignore[reportMissingImports]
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

image = cv2.imread("grayscale_to_convert.png", cv2.IMREAD_GRAYSCALE)

# שינוי פיקסלים
image[0,0] = 0
image[-1,-1] = 255

normalized_image = normalize(image)

min_val = np.min(normalized_image)
max_val = np.max(normalized_image)
mean_val = np.mean(normalized_image)

print(f"After changing pixels:")
print(f"Min: {min_val}")
print(f"Max: {max_val}")
print(f"Mean: {mean_val:.2f}")
