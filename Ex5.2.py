import cv2 # pyright: ignore[reportMissingImports]
import numpy as np

image = cv2.imread("grayscale_to_convert.png", cv2.IMREAD_GRAYSCALE)

if image is None:
    print("Error: could not load image")
else:
    min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(image)
    mean_val = np.mean(image)
    factor = 255 / (max_val - min_val) if max_val != min_val else 1

    print(f"Min: {min_val}")
    print(f"Max: {max_val}")
    print(f"Mean: {mean_val:.2f}")
    print(f"Factor (255/(max-min)): {factor:.2f}")
