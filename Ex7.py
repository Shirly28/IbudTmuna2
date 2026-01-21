import cv2 # pyright: ignore[reportMissingImports]
import numpy as np
import matplotlib.pyplot as plt

image = cv2.imread("grayscale_to_convert.png")

if image is None:
    print("Error: could not load image")
else:
    if image.ndim == 3:
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    else:
        gray = image.copy()

    hist = np.zeros(256, dtype=int)
    for r in range(gray.shape[0]):
        for c in range(gray.shape[1]):
            value = gray[r, c]
            hist[value] += 1

    plt.bar(range(256), hist, color='black')
    plt.xlabel("Pixel value")
    plt.ylabel("Frequency")
    plt.title("Histogram")
    plt.show()
