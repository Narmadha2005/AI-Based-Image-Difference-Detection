import cv2
import numpy as np
from skimage.metrics import structural_similarity as ssim


def compare_images(img1, img2):
    """
    Compare two grayscale images using SSIM.
    Returns:
        similarity_percentage
        difference_image
    """

    score, diff = ssim(img1, img2, full=True)

    diff = (diff * 255).astype("uint8")

    similarity = score * 100

    return similarity, diff