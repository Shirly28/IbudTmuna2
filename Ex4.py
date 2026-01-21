import numpy as np
import cv2 # pyright: ignore[reportMissingImports]
import matplotlib.pyplot as plt

def create_low_contrast_image(fg, bg, height=200, width=200):
    # יוצרים תמונה מלאה בערך הרקע
    img = np.full((height, width), fill_value=fg, dtype=np.uint8)
    
    # פרמטרים לעיגול במרכז
    center = (width // 2, height // 2)
    radius = min(height, width) // 4
    
    # ציור העיגול בצבע החזית
    cv2.circle(img, center, radius, color=bg, thickness=-1)
    
    return img

# דוגמת שימוש
img_low_contrast = create_low_contrast_image(fg=100, bg=105)
plt.imshow(img_low_contrast, cmap='gray', vmin=0, vmax=255)
plt.axis('off')
plt.show()
