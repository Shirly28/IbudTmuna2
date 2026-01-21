import numpy as np
import matplotlib.pyplot as plt

def create_gradient_image(height, width):
    img = np.zeros((height, width), dtype=np.uint8)
    max_sum = (height - 1) + (width - 1)

    for y in range(height):
        for x in range(width):
            img[y, x] = int((y + x) / max_sum * 255)

    return img

if __name__ == "__main__":
    img = create_gradient_image(255, 255)
    plt.imshow(img, cmap='gray', vmin=0, vmax=255)
    plt.axis('off')
    plt.show()
