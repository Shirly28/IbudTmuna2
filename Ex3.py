import numpy as np
import matplotlib.pyplot as plt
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

def create_gradient_image(height, width):
    img = np.zeros((height, width), dtype=np.uint8)
    max_sum = (height - 1) + (width - 1)
    for y in range(height):
        for x in range(width):
            img[y, x] = int((y + x) / max_sum * 255)
    return img

# Crear imagen
img = create_gradient_image(255, 255)

# Aplicar brighten dos veces
img_np = brighten(img, 50, "np")
img_cv2 = brighten(img, 50, "cv2")

# Mostrar resultados
plt.subplot(1, 3, 1)
plt.imshow(img, cmap='gray', vmin=0, vmax=255)
plt.axis('off')
plt.title("Original")

plt.subplot(1, 3, 2)
plt.imshow(img_np, cmap='gray', vmin=0, vmax=255)
plt.axis('off')
plt.title("np.add")

plt.subplot(1, 3, 3)
plt.imshow(img_cv2, cmap='gray', vmin=0, vmax=255)
plt.axis('off')
plt.title("cv2.add")

plt.show()
