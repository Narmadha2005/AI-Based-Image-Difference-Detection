import cv2
from modules.align import align_images


def preprocess_images(img1, img2):
    """
    Complete preprocessing pipeline:
    1. Resize
    2. Align
    3. Convert to Gray
    4. Gaussian Blur
    """

    # Resize to same size
    h = min(img1.shape[0], img2.shape[0])
    w = min(img1.shape[1], img2.shape[1])

    img1 = cv2.resize(img1, (w, h))
    img2 = cv2.resize(img2, (w, h))

    # Align comparison image
    img1, img2 = align_images(img1, img2)

    # Convert to grayscale
    gray1 = cv2.cvtColor(img1, cv2.COLOR_BGR2GRAY)
    gray2 = cv2.cvtColor(img2, cv2.COLOR_BGR2GRAY)

    # Blur to remove small noise
    gray1 = cv2.GaussianBlur(gray1, (5, 5), 0)
    gray2 = cv2.GaussianBlur(gray2, (5, 5), 0)

    return gray1, gray2